// Web Push: criptografia aes128gcm (RFC 8291/8188) e assinatura VAPID (RFC 8292), só com WebCrypto.
const te = new TextEncoder();
export const b64u = {
  enc: buf => { let s = ''; for (const b of new Uint8Array(buf)) s += String.fromCharCode(b); return btoa(s).replace(/\+/g, '-').replace(/\//g, '_').replace(/=+$/, ''); },
  dec: s => Uint8Array.from(atob(s.replace(/-/g, '+').replace(/_/g, '/') + '='.repeat((4 - s.length % 4) % 4)), c => c.charCodeAt(0)),
};
const junta = (...partes) => { const out = new Uint8Array(partes.reduce((n, p) => n + p.length, 0)); let i = 0; for (const p of partes) { out.set(p, i); i += p.length; } return out; };
async function hkdf(salt, ikm, info, bytes) {
  const k = await crypto.subtle.importKey('raw', ikm, 'HKDF', false, ['deriveBits']);
  return new Uint8Array(await crypto.subtle.deriveBits({ name: 'HKDF', hash: 'SHA-256', salt, info }, k, bytes * 8));
}
const jwkPublico = raw => ({ kty: 'EC', crv: 'P-256', x: b64u.enc(raw.slice(1, 33)), y: b64u.enc(raw.slice(33, 65)) });

// teste: permite fixar salt e chave do servidor (vetor oficial do RFC 8291)
export async function cifrar(texto, p256dh, auth, teste = {}) {
  const ua = b64u.dec(p256dh), segredo = b64u.dec(auth);
  const salt = teste.salt ? b64u.dec(teste.salt) : crypto.getRandomValues(new Uint8Array(16));
  let asPriv, asPub;
  if (teste.asPrivado) {
    asPub = b64u.dec(teste.asPublico);
    asPriv = await crypto.subtle.importKey('jwk', { ...jwkPublico(asPub), d: teste.asPrivado }, { name: 'ECDH', namedCurve: 'P-256' }, false, ['deriveBits']);
  } else {
    const par = await crypto.subtle.generateKey({ name: 'ECDH', namedCurve: 'P-256' }, true, ['deriveBits']);
    asPriv = par.privateKey; asPub = new Uint8Array(await crypto.subtle.exportKey('raw', par.publicKey));
  }
  const uaKey = await crypto.subtle.importKey('raw', ua, { name: 'ECDH', namedCurve: 'P-256' }, false, []);
  const ecdh = new Uint8Array(await crypto.subtle.deriveBits({ name: 'ECDH', public: uaKey }, asPriv, 256));
  const ikm = await hkdf(segredo, ecdh, junta(te.encode('WebPush: info\0'), ua, asPub), 32);
  const cek = await hkdf(salt, ikm, te.encode('Content-Encoding: aes128gcm\0'), 16);
  const nonce = await hkdf(salt, ikm, te.encode('Content-Encoding: nonce\0'), 12);
  const chave = await crypto.subtle.importKey('raw', cek, 'AES-GCM', false, ['encrypt']);
  const cifra = new Uint8Array(await crypto.subtle.encrypt({ name: 'AES-GCM', iv: nonce }, chave, junta(te.encode(texto), new Uint8Array([2]))));
  const cab = new Uint8Array(21); cab.set(salt); new DataView(cab.buffer).setUint32(16, 4096); cab[20] = 65;
  return junta(cab, asPub, cifra);
}

export async function vapid(endpoint, publico, jwkPrivado, sub, agora = Date.now()) {
  const h = b64u.enc(te.encode(JSON.stringify({ typ: 'JWT', alg: 'ES256' })));
  const c = b64u.enc(te.encode(JSON.stringify({ aud: new URL(endpoint).origin, exp: Math.floor(agora / 1000) + 12 * 3600, sub })));
  const k = await crypto.subtle.importKey('jwk', JSON.parse(jwkPrivado), { name: 'ECDSA', namedCurve: 'P-256' }, false, ['sign']);
  const sig = await crypto.subtle.sign({ name: 'ECDSA', hash: 'SHA-256' }, k, te.encode(h + '.' + c));
  return `vapid t=${h}.${c}.${b64u.enc(sig)}, k=${publico}`;
}

// Formato "declarative web push" (iOS 18.4+); o service worker também lê esse mesmo JSON.
export const mensagem = (origem, { titulo, corpo, tag }) =>
  JSON.stringify({ web_push: 8030, notification: { title: titulo, body: corpo, navigate: origem + '/', tag, silent: false } });

export async function enviar(insc, texto, env, origem) {
  const corpo = await cifrar(texto, insc.p256dh, insc.auth);
  const res = await fetch(insc.endpoint, {
    method: 'POST', body: corpo,
    headers: { authorization: await vapid(insc.endpoint, env.VAPID_PUBLIC, env.VAPID_JWK, origem), 'content-encoding': 'aes128gcm', 'content-type': 'application/octet-stream', ttl: '3600', urgency: 'high' },
  });
  return res.status;
}
