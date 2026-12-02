// Decide quais notificações mandar agora. Função pura: o Worker chama a cada minuto e
// manda só as que ainda não foram enviadas (chave única por aviso).
import { agendaDoDia, somaDias, estoqueBaixo, diasDeEstoque, diaPlacebo, historico } from '../public/agenda.js';

const min = h => +h.slice(0, 2) * 60 + +h.slice(3);
const lista = n => n.length < 2 ? n[0] : n.slice(0, -1).join(', ') + ' e ' + n.at(-1);
const NOMES = ['Lua', 'princesa', 'Luana'];
const TXT = [
  (l, v) => [`Hora do remédio`, `Miau! Hora de tomar ${l}, ${v}.`],
  (l, v) => [`Ainda não tomou?`, `Tô te esperando… já tomou ${l}, ${v}?`],
  (l, v, h) => [`Ainda não tomou?`, `${v[0].toUpperCase() + v.slice(1)}, ${l} das ${h} ainda tá pendente.`],
  (l, v, h) => [`Última chamada da Mirna`, `${l} das ${h}. Toca aqui e me conta se tomou, ${v}.`],
];

// meds: com criado = {data, hora} em São Paulo; feito(med, data, hora): dose resolvida
export function planejar({ meds, feito, hoje, agora, comHistorico = false }) {
  const ag = min(agora), grupos = new Map(), out = [];
  for (const [data, desloc] of [[somaDias(hoje, -1), -1440], [hoje, 0]]) {
    for (const x of agendaDoDia(meds, data)) {
      const m = meds.find(y => y.id === x.med);
      if (feito(x.med, data, x.hora)) continue;
      if (m.criado && (data < m.criado.data || (data === m.criado.data && x.hora < m.criado.hora))) continue; // dose anterior ao cadastro
      const delta = ag - (min(x.hora) + desloc);
      if (delta < 0 || delta >= 180) continue;
      const etapa = delta < 60 ? Math.floor(delta / 15) : 'parc', k = `${data}|${x.hora}|${etapa}`;
      if (!grupos.has(k)) grupos.set(k, { data, hora: x.hora, etapa, meds: [] });
      grupos.get(k).meds.push(m);
    }
  }
  for (const g of grupos.values()) {
    const ids = g.meds.map(m => m.id).join('.'), nomes = g.meds.map(m => m.nome + (diaPlacebo(m, g.data) ? ' (o sem hormônio)' : ''));
    const v = NOMES[(min(g.hora) + g.meds[0].id) % NOMES.length], tag = `dose-${g.data}-${g.hora}`;
    if (g.etapa === 'parc') out.push({ chave: `d|${g.data}|${g.hora}|p|${ids}`, para: 'parceiro', titulo: 'Dose esquecida', corpo: `A Lua ainda não marcou ${lista(nomes)} das ${g.hora}.`, tag });
    else { const [titulo, corpo] = TXT[g.etapa](lista(nomes), v, g.hora); out.push({ chave: `d|${g.data}|${g.hora}|${g.etapa}|${ids}`, para: 'princesa', titulo, corpo, tag }); }
  }
  if (agora >= '10:00') for (const m of meds) {
    if (m.arq || !estoqueBaixo(m, hoje)) continue;
    const n = diasDeEstoque(m, hoje);
    for (const para of ['princesa', 'parceiro']) out.push({ chave: `e|${hoje}|${m.id}|${para}`, para, titulo: 'Estoque acabando', corpo: `${m.nome} dá pra só mais ${n} ${n === 1 ? 'dia' : 'dias'}. Hora de comprar!`, tag: `estoque-${m.id}` });
  }
  if (comHistorico) {
    const h = historico(meds, feito, hoje); // parceiro: só no selo de 30 dias (as conquistas de 2 em 2 aparecem no app)
    if (h.mes.at(-1) === hoje) out.push({ chave: `m|${hoje}`, para: 'parceiro', titulo: 'Conquista da Lua', corpo: `A Lua completou ${h.st} dias seguidos sem esquecer! Manda um carinho pra ela.`, tag: 'marco' });
  }
  return out;
}
