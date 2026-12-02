import { test } from 'node:test';
import assert from 'node:assert/strict';
import { historico, diaPlacebo, emPausa, diaCiclo, tomaNoDia, agendaDoDia, diasDeEstoque, somaDias, diaSemana, hojeSP, horaSP } from '../public/agenda.js';

const pilula = { id: 1, uso: 'agendado', freq: 'ciclo', ciclo: [21, 7], ciclo_inicio: '2026-11-19', horarios: ['08:00'], dose: 1, estoque: 4 };

test('ciclo 21+7: dia 1, último dia de pílula, pausa e nova cartela', () => {
  assert.equal(diaCiclo(pilula, '2026-11-19'), 1);
  assert.equal(diaCiclo(pilula, '2026-12-02'), 14);
  assert.equal(emPausa(pilula, '2026-12-09'), false); // dia 21
  assert.equal(emPausa(pilula, '2026-12-10'), true);  // dia 22 = pausa
  assert.equal(emPausa(pilula, '2026-12-16'), true);  // dia 28
  assert.equal(emPausa(pilula, '2026-12-17'), false); // nova cartela
  assert.equal(emPausa(pilula, '2026-11-18'), true);  // antes do início também cicla
});

test('dias da semana, início, fim e arquivado', () => {
  const m = { id: 2, uso: 'agendado', freq: 'semana', dias: [1, 4], horarios: ['09:00'], dose: 1, inicio: '2026-12-01', fim: '2026-12-31' };
  assert.equal(diaSemana('2026-12-07'), 1);
  assert.equal(tomaNoDia(m, '2026-12-07'), true);  // segunda
  assert.equal(tomaNoDia(m, '2026-12-08'), false); // terça
  assert.equal(tomaNoDia(m, '2026-11-30'), false); // antes do início
  assert.equal(tomaNoDia({ ...m, fim: '2026-12-05' }, '2026-12-07'), false);
  assert.equal(tomaNoDia({ ...m, arq: 1 }, '2026-12-07'), false);
  assert.equal(tomaNoDia({ ...m, uso: 'precisar' }, '2026-12-07'), false);
});

test('agenda do dia ordenada por horário', () => {
  const meds = [{ id: 3, uso: 'agendado', freq: 'diario', horarios: ['20:00', '08:00'], dose: 1 }, pilula];
  assert.deepEqual(agendaDoDia(meds, '2026-12-02'), [{ med: 1, hora: '08:00' }, { med: 3, hora: '08:00' }, { med: 3, hora: '20:00' }]);
  assert.deepEqual(agendaDoDia(meds, '2026-12-10'), [{ med: 3, hora: '08:00' }, { med: 3, hora: '20:00' }]); // pílula em pausa
});

test('dias de estoque pulam a pausa e param no fim do tratamento', () => {
  assert.equal(diasDeEstoque(pilula, '2026-12-02'), 4);                    // 4 comprimidos, todo dia
  assert.equal(diasDeEstoque({ ...pilula, estoque: 9 }, '2026-12-02'), 16); // 8 dias de pílula + 7 de pausa + 1º da cartela nova
  const amox = { id: 4, uso: 'agendado', freq: 'diario', horarios: ['08:00', '20:00'], dose: 1, estoque: 100, fim: '2026-12-06' };
  assert.equal(diasDeEstoque(amox, '2026-12-02'), 5);
  assert.equal(diasDeEstoque({ uso: 'estoque', estoque: 3 }, '2026-12-02'), null);
});

test('Ammy: 24 ativos + 4 sem hormônio, toma todo dia e emenda a cartela', () => {
  const ammy = { id: 5, uso: 'agendado', freq: 'ciclo', ciclo: [24, 4], placebo: 1, ciclo_inicio: '2026-12-01', horarios: ['21:00'], dose: 1, estoque: 30 };
  assert.equal(diaCiclo(ammy, '2026-12-24'), 24);
  assert.equal(diaPlacebo(ammy, '2026-12-24'), false);
  assert.equal(diaPlacebo(ammy, '2026-12-25'), true);   // 1º verde
  assert.equal(tomaNoDia(ammy, '2026-12-25'), true);    // continua lembrando
  assert.equal(diaCiclo(ammy, '2026-12-29'), 1);        // cartela nova no dia seguinte ao 28º
  assert.equal(diasDeEstoque(ammy, '2026-12-01'), 30);  // consome todo dia
  assert.equal(tomaNoDia({ ...ammy, placebo: 0 }, '2026-12-25'), false); // sem placebo = pausa de verdade
});

test('histórico: conquista a cada 2 dias, selo aos 30, esquecer zera', () => {
  const m = [{ id: 1, uso: 'agendado', freq: 'diario', horarios: ['08:00'], dose: 1, inicio: '2026-11-01' }];
  const feitos = new Set(); for (let k = 0; k < 30; k++) feitos.add(somaDias('2026-11-01', k));
  let h = historico(m, (_, d) => feitos.has(d), '2026-11-30');
  assert.deepEqual([h.st, h.dois.length, h.mes], [30, 15, ['2026-11-30']]);
  h = historico(m, (_, d) => feitos.has(d), '2026-12-01');                 // hoje pendente: mantém 30
  assert.equal(h.st, 30);
  feitos.delete('2026-11-10');                                             // esqueceu dia 10
  h = historico(m, (_, d) => feitos.has(d), '2026-11-30');
  assert.deepEqual([h.st, h.dois.slice(0, 6)], [20, ['2026-11-02', '2026-11-04', '2026-11-06', '2026-11-08', '2026-11-12', '2026-11-14']]);
});

test('datas e fuso de São Paulo', () => {
  assert.equal(somaDias('2026-12-31', 1), '2027-01-01');
  assert.equal(hojeSP(new Date('2026-12-03T02:30:00Z')), '2026-12-02'); // 23:30 em SP
  assert.equal(horaSP(new Date('2026-12-03T02:30:00Z')), '23:30');
});
