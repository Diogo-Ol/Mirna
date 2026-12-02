// Regras de agenda da Mirna. Usado pelo app (navegador) e pelo servidor (Worker).
// Datas são sempre 'AAAA-MM-DD' e horas 'HH:MM', no fuso de São Paulo.
export const TZ = 'America/Sao_Paulo';

export const hojeSP = (d = new Date()) =>
  new Intl.DateTimeFormat('en-CA', { timeZone: TZ, year: 'numeric', month: '2-digit', day: '2-digit' }).format(d);
export const horaSP = (d = new Date()) =>
  new Intl.DateTimeFormat('en-GB', { timeZone: TZ, hour: '2-digit', minute: '2-digit', hourCycle: 'h23' }).format(d);

const num = s => Date.UTC(+s.slice(0, 4), +s.slice(5, 7) - 1, +s.slice(8, 10)) / 864e5;
export const difDias = (a, b) => num(a) - num(b);
export const somaDias = (s, n) => new Date((num(s) + n) * 864e5).toISOString().slice(0, 10);
export const diaSemana = s => new Date(num(s) * 864e5).getUTCDay();

const posCiclo = (m, data) => { const [on, off] = m.ciclo, t = on + off; return ((difDias(data, m.ciclo_inicio) % t) + t) % t; };
export const emPausa = (m, data) => m.freq === 'ciclo' && posCiclo(m, data) >= m.ciclo[0];
// cartelas como a do Ammy (24 + 4): nos dias de "pausa" ela toma o comprimido sem hormônio
export const diaPlacebo = (m, data) => !!m.placebo && emPausa(m, data);
export const diaCiclo = (m, data) => posCiclo(m, data) + 1;

export function tomaNoDia(m, data) {
  if (m.uso !== 'agendado' || m.arq) return false;
  if (m.inicio && data < m.inicio) return false;
  if (m.fim && data > m.fim) return false;
  if (m.freq === 'semana') return m.dias.includes(diaSemana(data));
  if (m.freq === 'ciclo') return !!m.placebo || !emPausa(m, data);
  return true;
}

export const agendaDoDia = (meds, data) =>
  meds.flatMap(m => tomaNoDia(m, data) ? m.horarios.map(hora => ({ med: m.id, hora })) : [])
    .sort((a, b) => a.hora.localeCompare(b.hora) || a.med - b.med);

// Quantos dias de calendário o estoque cobre a partir de `desde`, respeitando pausas e dias da semana.
export function diasDeEstoque(m, desde) {
  if (m.uso !== 'agendado' || m.estoque == null) return null;
  let resto = m.estoque;
  for (let k = 0; k < 400; k++) {
    const d = somaDias(desde, k);
    if (m.fim && d > m.fim) return k;           // o tratamento acaba antes do estoque
    if (!tomaNoDia(m, d)) continue;
    const precisa = m.dose * m.horarios.length;
    if (resto < precisa) return k;
    resto -= precisa;
  }
  return 400;
}
export const estoqueBaixo = (m, desde) => { const d = diasDeEstoque(m, desde); return d != null && d <= 5; };

// Sequência de dias sem esquecer e marcos: conquista a cada 2 dias, selo a cada 30. feito(med, data, hora) = dose tomada ou pulada de propósito.
export function historico(meds, feito, hoje, limite = 200) {
  const ini = meds.filter(m => m.uso === 'agendado').map(m => m.inicio || hoje).sort()[0] || hoje, lim = somaDias(hoje, -limite);
  let st = 0; const dois = [], mes = [];
  for (let d = ini > lim ? ini : lim; d <= hoje; d = somaDias(d, 1)) {
    const ag = agendaDoDia(meds, d);
    if (!ag.length) continue;
    const ok = ag.every(x => feito(x.med, d, x.hora));
    if (d === hoje && !ok) break;          // hoje ainda em andamento: nem conta, nem quebra
    if (!ok) { st = 0; continue; }
    st++; if (st % 2 === 0) dois.push(d); if (st % 30 === 0) mes.push(d);
  }
  return { st, dois, mes };
}
