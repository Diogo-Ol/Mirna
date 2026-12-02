// Empacota public/ dentro do Worker (gera src/estaticos.js).
// Motivo: o upload de "assets" da Cloudflare usa um token próprio que o proxy desta sessão substitui.
import { readdirSync, readFileSync, writeFileSync } from 'node:fs';
import { createHash } from 'node:crypto';
const TIPOS = { '.html': 'text/html; charset=utf-8', '.js': 'text/javascript; charset=utf-8', '.png': 'image/png' };
const out = {};
for (const f of readdirSync('public')) {
  const ext = f.slice(f.lastIndexOf('.')), tipo = TIPOS[ext];
  if (!tipo) continue;
  const buf = readFileSync('public/' + f);
  out['/' + f] = { tipo, b64: ext === '.png', corpo: ext === '.png' ? buf.toString('base64') : buf.toString('utf8') };
}
const versao = createHash('sha256').update(JSON.stringify(out)).digest('hex').slice(0, 12); // muda a cada deploy com mudança no app
writeFileSync('src/estaticos.js', '// gerado por scripts/estaticos.js — não editar\nexport const VERSAO = ' + JSON.stringify(versao) + ';\nexport default ' + JSON.stringify(out) + ';\n');
console.log('estáticos:', Object.keys(out).join(', '));
