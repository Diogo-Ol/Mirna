-- Mirna · banco D1
CREATE TABLE IF NOT EXISTS pessoas (
  id INTEGER PRIMARY KEY,
  papel TEXT NOT NULL UNIQUE CHECK (papel IN ('princesa','parceiro')),
  token TEXT NOT NULL UNIQUE
);
-- cada remédio guarda seus campos em JSON (validados no Worker)
CREATE TABLE IF NOT EXISTS meds (
  id INTEGER PRIMARY KEY,
  dados TEXT NOT NULL,
  criado TEXT NOT NULL DEFAULT (datetime('now'))
);
-- só doses resolvidas ficam aqui; pendente = sem linha
CREATE TABLE IF NOT EXISTS doses (
  med INTEGER NOT NULL,
  data TEXT NOT NULL,
  hora TEXT NOT NULL,
  st TEXT NOT NULL CHECK (st IN ('tomei','pulei')),
  em TEXT,
  motivo TEXT,
  PRIMARY KEY (med, data, hora)
);
CREATE INDEX IF NOT EXISTS doses_data ON doses (data);
-- preferências compartilhadas (ex.: acessório da Mirna)
CREATE TABLE IF NOT EXISTS ajustes (
  chave TEXT PRIMARY KEY,
  valor TEXT NOT NULL
);
-- aparelhos que recebem notificação
CREATE TABLE IF NOT EXISTS inscricoes (
  endpoint TEXT PRIMARY KEY,
  papel TEXT NOT NULL CHECK (papel IN ('princesa','parceiro')),
  p256dh TEXT NOT NULL,
  auth TEXT NOT NULL,
  criado TEXT NOT NULL DEFAULT (datetime('now')),
  ok_em TEXT,
  falhas INTEGER NOT NULL DEFAULT 0
);
-- avisos já enviados (cada aviso sai uma vez só)
CREATE TABLE IF NOT EXISTS avisos (
  chave TEXT PRIMARY KEY,
  em TEXT NOT NULL DEFAULT (datetime('now'))
);
