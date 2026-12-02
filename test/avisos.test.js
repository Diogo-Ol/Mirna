import { test } from 'node:test';
import assert from 'node:assert/strict';
import { planejar } from '../src/avisos.js';

const vit = { id: 1, nome: 'Vitamina D', uso: 'agendado', freq: 'diario', horarios: ['08:00'], dose: 1, estoque: 30, inicio: '2026-11-01' };
const ammy = { id: 2, nome: 'Ammy', uso: 'agendado', freq: 'ciclo', ciclo: [24, 4], placebo: 1, ciclo_inicio: '2026-11-07', horarios: ['08:00'], dose: 1, estoque: 30, inicio: '2026-11-01' };
const nada = () => false;
const p = (agora, o = {}) => planejar({ meds: [vit], feito: nada, hoje: '2026-12-02', agora, ...o });

test('lembra no horário, insiste a cada 15 min e avisa o parceiro com 1 h', () => {
  assert.deepEqual(p('07:59'), []);
  const a = p('08:00');
  assert.equal(a.length, 1); assert.equal(a[0].para, 'princesa'); assert.match(a[0].corpo, /Miau! Hora de tomar Vitamina D/);
  assert.equal(p('08:14')[0].chave, a[0].chave);                     // mesma etapa = mesma chave (não repete)
  assert.match(p('08:15')[0].titulo, /Ainda não tomou/);
  assert.match(p('08:45')[0].titulo, /Última chamada/);
  const parc = p('09:00');
  assert.equal(parc[0].para, 'parceiro'); assert.match(parc[0].corpo, /A Lua ainda não marcou Vitamina D das 08:00/);
  assert.deepEqual(p('11:00').filter(x => x.chave.startsWith('d|')), []); // depois de 3 h, silêncio
});

test('dose marcada (tomei ou pulei) para de avisar', () => {
  assert.deepEqual(p('08:20', { feito: () => true }), []);
});

test('agrupa remédios do mesmo horário e marca o sem hormônio do Ammy', () => {
  const a = planejar({ meds: [vit, ammy], feito: nada, hoje: '2026-12-02', agora: '08:00' });
  assert.equal(a.length, 1);
  assert.match(a[0].corpo, /Vitamina D e Ammy \(o sem hormônio\)/); // 02/12 = dia 26 da cartela
});

test('dose das 23:30 continua insistindo depois da meia-noite', () => {
  const noite = { ...vit, horarios: ['23:30'] };
  const a = planejar({ meds: [noite], feito: nada, hoje: '2026-12-03', agora: '00:05' });
  assert.equal(a[0].chave, 'd|2026-12-02|23:30|2|1');
});

test('não avisa dose de antes do cadastro', () => {
  assert.deepEqual(p('09:10', { meds: [{ ...vit, criado: { data: '2026-12-02', hora: '09:05' } }] }), []);
});

test('estoque baixo avisa os dois, a partir das 10h', () => {
  const pouco = { ...vit, estoque: 3 };
  assert.equal(p('09:59', { meds: [pouco], feito: () => true }).length, 0);
  const a = p('10:00', { meds: [pouco], feito: () => true });
  assert.deepEqual(a.map(x => x.para), ['princesa', 'parceiro']);
  assert.match(a[0].corpo, /Vitamina D dá pra só mais 3 dias/);
});

test('selo de 30 dias avisa o parceiro no dia', () => {
  const m = { ...vit, inicio: '2026-11-03' };
  const a = planejar({ meds: [m], feito: () => true, hoje: '2026-12-02', agora: '20:00', comHistorico: true });
  assert.ok(a.some(x => x.chave === 'm|2026-12-02' && x.para === 'parceiro' && /30 dias seguidos/.test(x.corpo)));
  const m2 = { ...vit, inicio: '2026-11-29' }; // 4 dias: conquista do app, sem notificação
  assert.ok(!planejar({ meds: [m2], feito: () => true, hoje: '2026-12-02', agora: '20:00', comHistorico: true }).some(x => x.chave.startsWith('m|')));
});
