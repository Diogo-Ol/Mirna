# Mirna 🌼🐈‍⬛

App pessoal de lembrete de remédios, feito pra princesa. Web app (PWA) na Cloudflare.

**Endereço:** https://mirna.margarida-mirna.workers.dev (entra só com o link secreto de cada pessoa)

## Estrutura
- `public/index.html` — o app (telas, animações da Mirna)
- `public/agenda.js` — regras da agenda (ciclo, dias da semana, estoque), usadas pelo app e pelo servidor
- `src/worker.js` — servidor (API, login por link secreto, banco D1)
- `schema.sql` — tabelas do banco
- `test/` — testes (`npm test`)
- `docs/` — especificação, protótipo e iconografia

## Publicar
```
npm run deploy
```
O `build` empacota `public/` dentro do Worker (`src/estaticos.js`).
