import { hojeSP, horaSP, somaDias } from '../public/agenda.js';
import ESTATICOS, { VERSAO } from './estaticos.js';
import { mensagem, enviar } from './push.js';
import { planejar } from './avisos.js';

const UNS = ['comprimido', 'cápsula', 'gotas', 'ml', 'sachê'];
const PARTES = ['cabeca', 'rosto', 'pescoco', 'corpo'], ITEM = /^[a-z0-9-]{1,24}$/;
const DATA = /^\d{4}-\d{2}-\d{2}$/, HORA = /^([01]\d|2[0-3]):[0-5]\d$/, MES = /^\d{4}-(0[1-9]|1[0-2])$/, TOKEN = /^[A-Za-z0-9_-]{24,64}$/;

const json = (o, status = 200, h = {}) =>
  new Response(JSON.stringify(o), { status, headers: { 'content-type': 'application/json; charset=utf-8', 'cache-control': 'no-store', ...h } });
const erro = (msg, status = 400) => json({ erro: msg }, status);
const lerCookie = (req, k) => (req.headers.get('cookie') || '').split(/;\s*/).find(c => c.startsWith(k + '='))?.slice(k.length + 1);
const novoToken = () => btoa(String.fromCharCode(...crypto.getRandomValues(new Uint8Array(24)))).replace(/\+/g, '-').replace(/\//g, '_').replace(/=+$/, '');
const cookieDe = tok => `mk=${tok}; Path=/; Max-Age=34560000; HttpOnly; Secure; SameSite=Lax`;

async function quem(env, tok) {
  if (!tok || !TOKEN.test(tok)) return null;
  return env.DB.prepare('SELECT id, papel, token FROM pessoas WHERE token = ?').bind(tok).first();
}

const int = (v, min, max) => { const n = Math.round(Number(v)); if (!Number.isFinite(n) || n < min || n > max) throw new Error('número inválido'); return n; };
const txt = (v, max) => String(v ?? '').trim().slice(0, max);
const data = v => { if (v == null || v === '') return null; if (!DATA.test(v)) throw new Error('data inválida'); return v; };

// Validação de tudo que chega do app (fronteira de confiança).
function validarMed(d) {
  const uso = ['estoque', 'precisar', 'agendado'].includes(d.uso) ? d.uso : (() => { throw new Error('uso inválido'); })();
  const m = {
    nome: txt(d.nome, 60), un: UNS.includes(d.un) ? d.un : 'comprimido', uso,
    estoque: d.estoque === '' || d.estoque == null ? null : int(d.estoque, 0, 100000),
    validade: d.validade ? (MES.test(d.validade) ? d.validade : (() => { throw new Error('validade inválida'); })()) : null,
    obs: txt(d.obs, 120), arq: d.arq ? 1 : 0,
  };
  if (!m.nome) throw new Error('nome obrigatório');
  if (uso === 'precisar') { m.dose = int(d.dose ?? 1, 1, 50); m.intervalo = int(d.intervalo ?? 6, 1, 72); }
  if (uso === 'agendado') {
    m.dose = int(d.dose ?? 1, 1, 50);
    m.horarios = [...new Set((d.horarios || []).filter(h => HORA.test(h)))].sort().slice(0, 8);
    if (!m.horarios.length) throw new Error('pelo menos um horário');
    m.freq = ['diario', 'semana', 'ciclo'].includes(d.freq) ? d.freq : 'diario';
    m.inicio = data(d.inicio); m.fim = data(d.fim);
    if (m.freq === 'semana') { m.dias = [...new Set((d.dias || []).map(n => int(n, 0, 6)))].sort(); if (!m.dias.length) throw new Error('escolha os dias'); }
    if (m.freq === 'ciclo') { m.ciclo = [int(d.ciclo?.[0], 1, 90), int(d.ciclo?.[1], 0, 90)]; m.placebo = d.placebo && m.ciclo[1] > 0 ? 1 : 0; m.ciclo_inicio = data(d.ciclo_inicio) || data(d.inicio) || null; if (!m.ciclo_inicio) throw new Error('informe o 1º dia da cartela'); }
  }
  return m;
}

async function medsDe(env) {
  const { results } = await env.DB.prepare('SELECT id, dados, criado FROM meds ORDER BY id').all();
  return results.map(r => ({ id: r.id, ...JSON.parse(r.dados), criadoUTC: r.criado }));
}
const contaInscricoes = async env => Object.fromEntries((await env.DB.prepare('SELECT papel, count(*) AS n FROM inscricoes GROUP BY papel').all()).results.map(r => [r.papel, r.n]));

// manda um aviso pra todos os aparelhos de um papel; limpa inscrições mortas
async function avisar(env, origem, para, aviso) {
  const { results } = await env.DB.prepare('SELECT * FROM inscricoes WHERE papel = ?').bind(para).all();
  let ok = 0, mortas = 0;
  for (const i of results) {
    let st = 0;
    try { st = await enviar(i, mensagem(origem, aviso), env, origem); } catch { st = 0; }
    if (st >= 200 && st < 300) { ok++; await env.DB.prepare("UPDATE inscricoes SET ok_em = datetime('now'), falhas = 0 WHERE endpoint = ?").bind(i.endpoint).run(); }
    else if (st === 404 || st === 410) { mortas++; await env.DB.prepare('DELETE FROM inscricoes WHERE endpoint = ?').bind(i.endpoint).run(); }
    else await env.DB.prepare('UPDATE inscricoes SET falhas = falhas + 1 WHERE endpoint = ?').bind(i.endpoint).run();
  }
  return { ok, falhas: results.length - ok, mortas, total: results.length };
}

async function relogio(env, quando, origem) {
  const hoje = hojeSP(quando), agora = horaSP(quando);
  const meds = (await medsDe(env)).map(m => { const c = new Date(m.criadoUTC.replace(' ', 'T') + 'Z'); return { ...m, criado: { data: hojeSP(c), hora: horaSP(c) } }; });
  const comHistorico = +agora.slice(3) % 10 === 0; // marcos: confere de 10 em 10 min (histórico é mais pesado)
  const { results: doses } = await env.DB.prepare('SELECT med, data, hora FROM doses WHERE data >= ?').bind(somaDias(hoje, comHistorico ? -200 : -1)).all();
  const feitas = new Set(doses.map(d => d.med + '|' + d.data + '|' + d.hora));
  const avisos = planejar({ meds, feito: (m, d, h) => feitas.has(m + '|' + d + '|' + h), hoje, agora, comHistorico });
  const enviados = [];
  for (const a of avisos) {
    const r = await env.DB.prepare('INSERT OR IGNORE INTO avisos (chave) VALUES (?)').bind(a.chave).run();
    if (!r.meta.changes) continue; // já foi
    enviados.push(a.chave);
    const res = await avisar(env, origem, a.para, a);
    // os lembretes dela pararam de chegar: avisa o parceiro uma vez por dia
    if (a.para === 'princesa' && res.mortas && res.total === res.mortas) {
      const s = await env.DB.prepare('INSERT OR IGNORE INTO avisos (chave) VALUES (?)').bind('s|' + hoje).run();
      if (s.meta.changes) await avisar(env, origem, 'parceiro', { titulo: 'Lembretes da Lua desligados', corpo: 'As notificações pararam de chegar no celular dela. Pede pra ela abrir a Mirna e reativar em Ajustes.', tag: 'saude' });
    }
  }
  if (agora === '03:00') await env.DB.prepare("DELETE FROM avisos WHERE em < datetime('now', '-5 days')").run();
  return { hoje, agora, planejados: avisos.map(a => a.chave), enviados };
}
const ajustaEstoque = (env, id, delta) => env.DB.prepare(
  "UPDATE meds SET dados = json_set(dados, '$.estoque', max(0, json_extract(dados, '$.estoque') + ?)) WHERE id = ? AND json_extract(dados, '$.estoque') IS NOT NULL"
).bind(delta, id);

async function api(req, env, url, eu) {
  const rota = req.method + ' ' + url.pathname;
  const corpo = req.method === 'GET' ? {} : await req.json().catch(() => ({}));
  const princesa = eu.papel === 'princesa';

  if (rota === 'GET /api/estado') {
    const hoje = hojeSP();
    const { results: doses } = await env.DB.prepare('SELECT med, data, hora, st, em, motivo FROM doses WHERE data >= ? ORDER BY data, hora').bind(somaDias(hoje, -200)).all();
    const { results: aj } = await env.DB.prepare('SELECT chave, valor FROM ajustes').all();
    return json({ eu: eu.papel, hoje, agora: horaSP(), meds: (await medsDe(env)).map(({ criadoUTC, ...m }) => m), doses, ajustes: Object.fromEntries(aj.map(a => [a.chave, a.valor])), vapid: env.VAPID_PUBLIC, push: await contaInscricoes(env), versao: VERSAO });
  }

  if (rota === 'POST /api/dose' || rota === 'DELETE /api/dose') {
    if (!princesa) return erro('só a princesa marca doses', 403);
    const med = int(corpo.med, 1, 1e9), d = data(corpo.data), hora = corpo.hora;
    if (!d || !HORA.test(hora)) return erro('dose inválida');
    const m = (await medsDe(env)).find(x => x.id === med); if (!m) return erro('remédio não existe', 404);
    const antes = await env.DB.prepare('SELECT st FROM doses WHERE med = ? AND data = ? AND hora = ?').bind(med, d, hora).first();
    const tinha = antes?.st === 'tomei' ? 1 : 0;
    if (req.method === 'DELETE') {
      await env.DB.batch([env.DB.prepare('DELETE FROM doses WHERE med = ? AND data = ? AND hora = ?').bind(med, d, hora), ajustaEstoque(env, med, tinha * (m.dose || 1))]);
      return json({ ok: true });
    }
    const st = corpo.st === 'pulei' ? 'pulei' : 'tomei', tem = st === 'tomei' ? 1 : 0;
    const em = corpo.em && HORA.test(corpo.em) ? corpo.em : horaSP();
    await env.DB.batch([
      env.DB.prepare('INSERT INTO doses (med, data, hora, st, em, motivo) VALUES (?, ?, ?, ?, ?, ?) ON CONFLICT (med, data, hora) DO UPDATE SET st = excluded.st, em = excluded.em, motivo = excluded.motivo')
        .bind(med, d, hora, st, em, st === 'pulei' ? txt(corpo.motivo, 60) : null),
      ajustaEstoque(env, med, (tinha - tem) * (m.dose || 1)),
    ]);
    return json({ ok: true, em });
  }

  if (rota === 'POST /api/prn') {
    if (!princesa) return erro('só a princesa marca doses', 403);
    const med = int(corpo.med, 1, 1e9), m = (await medsDe(env)).find(x => x.id === med);
    if (!m || m.uso !== 'precisar') return erro('remédio inválido');
    const d = hojeSP(), hora = horaSP();
    await env.DB.batch([
      env.DB.prepare("INSERT OR IGNORE INTO doses (med, data, hora, st, em) VALUES (?, ?, ?, 'tomei', ?)").bind(med, d, hora, hora),
      ajustaEstoque(env, med, -(m.dose || 1)),
    ]);
    return json({ ok: true, data: d, hora });
  }

  if (rota === 'POST /api/med') {
    let m; try { m = validarMed(corpo); } catch (e) { return erro(e.message); }
    if (corpo.id) {
      const id = int(corpo.id, 1, 1e9);
      const r = await env.DB.prepare('UPDATE meds SET dados = ? WHERE id = ?').bind(JSON.stringify(m), id).run();
      if (!r.meta.changes) return erro('remédio não existe', 404);
      return json({ id, ...m });
    }
    const r = await env.DB.prepare('INSERT INTO meds (dados) VALUES (?)').bind(JSON.stringify(m)).run();
    return json({ id: r.meta.last_row_id, ...m });
  }

  if (rota === 'POST /api/med/comprar') {
    const id = int(corpo.id, 1, 1e9), n = int(corpo.n, 1, 10000);
    await env.DB.prepare("UPDATE meds SET dados = json_set(dados, '$.estoque', coalesce(json_extract(dados, '$.estoque'), 0) + ?) WHERE id = ?").bind(n, id).run();
    return json({ ok: true });
  }

  if (rota === 'POST /api/med/arquivar') {
    const id = int(corpo.id, 1, 1e9);
    await env.DB.prepare("UPDATE meds SET dados = json_set(dados, '$.arq', ?) WHERE id = ?").bind(corpo.arq ? 1 : 0, id).run();
    return json({ ok: true });
  }

  if (rota === 'POST /api/ajuste') {
    if (!princesa) return erro('só a princesa veste a Mirna', 403);
    const v = corpo.valor || {};
    if (corpo.chave !== 'roupa' || typeof v !== 'object' || Object.entries(v).some(([p, i]) => !PARTES.includes(p) || (i && !ITEM.test(i)))) return erro('ajuste inválido');
    await env.DB.prepare('INSERT INTO ajustes (chave, valor) VALUES (?, ?) ON CONFLICT (chave) DO UPDATE SET valor = excluded.valor').bind('roupa', JSON.stringify(v)).run();
    return json({ ok: true });
  }

  if (rota === 'POST /api/push/inscrever') {
    const ep = String(corpo.endpoint || ''), k = corpo.keys || {};
    if (!/^https:\/\/[^\s]{10,800}$/.test(ep) || !/^[A-Za-z0-9_-]{80,100}$/.test(k.p256dh || '') || !/^[A-Za-z0-9_-]{16,30}$/.test(k.auth || '')) return erro('inscrição inválida');
    await env.DB.prepare("INSERT INTO inscricoes (endpoint, papel, p256dh, auth) VALUES (?, ?, ?, ?) ON CONFLICT (endpoint) DO UPDATE SET papel = excluded.papel, p256dh = excluded.p256dh, auth = excluded.auth, falhas = 0")
      .bind(ep, eu.papel, k.p256dh, k.auth).run();
    return json({ ok: true, push: await contaInscricoes(env) });
  }

  if (rota === 'POST /api/push/sair') {
    await env.DB.prepare('DELETE FROM inscricoes WHERE endpoint = ? AND papel = ?').bind(String(corpo.endpoint || ''), eu.papel).run();
    return json({ ok: true });
  }

  if (rota === 'POST /api/push/teste') {
    const r = await avisar(env, url.origin, eu.papel, { titulo: 'Teste da Mirna', corpo: eu.papel === 'princesa' ? 'Miau! Se você me viu, tá tudo certo, Lua.' : 'Miau! Se você me viu, os avisos da Lua vão chegar aqui.', tag: 'teste' });
    return json(r);
  }

  if (rota === 'POST /api/diagnostico') { // só o parceiro: roda o relógio agora e mostra o que ele decidiu
    if (princesa) return erro('só o parceiro', 403);
    try { return json({ ok: true, ...(await relogio(env, new Date(), url.origin)), inscricoes: await contaInscricoes(env) }); }
    catch (e) { return json({ ok: false, erro: String(e && e.stack || e) }); }
  }

  if (rota === 'POST /api/link') {
    if (princesa) return erro('só o parceiro gera links', 403);
    const para = corpo.para === 'parceiro' ? 'parceiro' : 'princesa', tok = novoToken();
    await env.DB.prepare('UPDATE pessoas SET token = ? WHERE papel = ?').bind(tok, para).run();
    const h = para === 'parceiro' ? { 'set-cookie': cookieDe(tok) } : {};
    return json({ url: `${url.origin}/?k=${tok}` }, 200, h);
  }

  if (rota === 'GET /api/exportar') {
    const { results: doses } = await env.DB.prepare('SELECT * FROM doses ORDER BY data, hora').all();
    return json({ exportado: new Date().toISOString(), meds: await medsDe(env), doses }, 200, { 'content-disposition': `attachment; filename="mirna-${hojeSP()}.json"` });
  }

  return erro('não encontrado', 404);
}

const SEG = {
  'x-content-type-options': 'nosniff', 'referrer-policy': 'no-referrer', 'x-frame-options': 'DENY',
  'content-security-policy': "default-src 'self'; script-src 'self' 'unsafe-inline'; style-src 'self' 'unsafe-inline' https://fonts.googleapis.com; font-src https://fonts.gstatic.com; img-src 'self' data:; connect-src 'self'; frame-ancestors 'none'",
};
const comSeg = (res, extra = {}) => { const r = new Response(res.body, res); for (const [k, v] of Object.entries({ ...SEG, ...extra })) r.headers.set(k, v); return r; };

export default {
  async scheduled(evento, env, ctx) {
    ctx.waitUntil(relogio(env, new Date(evento.scheduledTime), env.ORIGEM));
  },
  async fetch(req, env) {
    const url = new URL(req.url);
    const k = url.searchParams.get('k');
    const tok = (k && TOKEN.test(k) ? k : null) || lerCookie(req, 'mk');

    if (url.pathname.startsWith('/api/')) {
      // pedidos que mudam dados precisam vir do próprio app
      if (req.method !== 'GET' && req.headers.get('origin') !== url.origin) return erro('origem inválida', 403);
      const eu = await quem(env, lerCookie(req, 'mk'));
      if (!eu) return erro('abra o app pelo seu link', 401);
      try { return await api(req, env, url, eu); } catch (e) { return erro(e.message || 'erro'); }
    }

    if (url.pathname === '/manifest.webmanifest') {
      const eu = await quem(env, tok);
      return json({
        name: 'Mirna', short_name: 'Mirna', lang: 'pt-BR', display: 'standalone',
        start_url: eu ? `/?k=${eu.token}` : '/', scope: '/', background_color: '#EBD6FB', theme_color: '#EBD6FB',
        icons: [{ src: '/icon-192.png', sizes: '192x192', type: 'image/png' }, { src: '/icon-512.png', sizes: '512x512', type: 'image/png' },
                { src: '/icon-maskable-512.png', sizes: '512x512', type: 'image/png', purpose: 'maskable' }],
      }, 200, { 'content-type': 'application/manifest+json' });
    }

    const arq = ESTATICOS[url.pathname === '/' ? '/index.html' : url.pathname];
    if (!arq) return comSeg(new Response('não encontrado', { status: 404 }));
    const corpo = arq.b64 ? Uint8Array.from(atob(arq.corpo), c => c.charCodeAt(0)) : arq.corpo;
    const res = new Response(corpo, { headers: { 'content-type': arq.tipo, 'cache-control': arq.b64 ? 'public, max-age=604800' : 'no-cache' } });
    // link secreto na URL: guarda num cookie só deste app (o iPhone separa o Safari do app instalado)
    if (k && (url.pathname === '/' || url.pathname === '/index.html') && await quem(env, k)) return comSeg(res, { 'set-cookie': cookieDe(k), 'cache-control': 'no-store' });
    return comSeg(res);
  },
};
