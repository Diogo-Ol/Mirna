import { test } from 'node:test';
import assert from 'node:assert/strict';
import { generateKeyPairSync, verify } from 'node:crypto';
import { cifrar, vapid, b64u } from '../src/push.js';

test('aes128gcm bate com o exemplo oficial do RFC 8291 (apêndice A)', async () => {
  const saida = await cifrar('When I grow up, I want to be a watermelon',
    'BCVxsr7N_eNgVRqvHtD0zTZsEc6-VV-JvLexhqUzORcxaOzi6-AYWXvTBHm4bjyPjs7Vd8pZGH6SRpkNtoIAiw4', 'BTBZMqHH6r4Tts7J_aSIgg', {
      salt: 'DGv6ra1nlYgDCS1FRnbzlw', asPrivado: 'yfWPiYE-n46HLnH0KqZOF1fJJU3MYrct3AELtAQ-oRw',
      asPublico: 'BP4z9KsN6nGRTbVYI_c7VJSPQTBtkgcy27mlmlMoZIIgDll6e3vCYLocInmYWAmS6TlzAC8wEqKK6PBru3jl7A8',
    });
  assert.equal(b64u.enc(saida), 'DGv6ra1nlYgDCS1FRnbzlwAAEABBBP4z9KsN6nGRTbVYI_c7VJSPQTBtkgcy27mlmlMoZIIgDll6e3vCYLocInmYWAmS6TlzAC8wEqKK6PBru3jl7A_yl95bQpu6cVPTpK4Mqgkf1CXztLVBSt2Ks3oZwbuwXPXLWyouBWLVWGNWQexSgSxsj_Qulcy4a-fN');
});

test('assinatura VAPID verifica com a chave pública', async () => {
  const { publicKey, privateKey } = generateKeyPairSync('ec', { namedCurve: 'prime256v1' });
  const pub = b64u.enc(publicKey.export({ type: 'spki', format: 'der' }).subarray(-65));
  const h = await vapid('https://web.push.apple.com/abc', pub, JSON.stringify(privateKey.export({ format: 'jwk' })), 'https://mirna.example', 1e12);
  const [, t, k] = h.match(/^vapid t=([^,]+), k=(.+)$/);
  assert.equal(k, pub);
  const [cab, corpo, sig] = t.split('.');
  assert.deepEqual(JSON.parse(Buffer.from(b64u.dec(corpo)).toString()), { aud: 'https://web.push.apple.com', exp: 1e9 + 43200, sub: 'https://mirna.example' });
  assert.ok(verify('sha256', Buffer.from(cab + '.' + corpo), { key: publicKey, dsaEncoding: 'ieee-p1363' }, Buffer.from(b64u.dec(sig))));
});
