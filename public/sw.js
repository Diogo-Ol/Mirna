// Mirna · service worker: mostra as notificações e abre o app ao tocar.
// service worker novo: recarrega as telas abertas pra pegar o app novo (não na 1ª instalação)
let atualizou = false;
self.addEventListener('install', () => { atualizou = !!self.registration.active; self.skipWaiting(); });
self.addEventListener('activate', e => e.waitUntil(self.clients.claim().then(() => atualizou && self.clients.matchAll({ type: 'window' }).then(cs => cs.forEach(c => c.navigate(c.url).catch(() => {}))))));
self.addEventListener('push', e => {
  let d = {};
  try { d = e.data.json(); } catch { d = { notification: { title: 'Mirna', body: e.data ? e.data.text() : '' } }; }
  const n = d.notification || {};
  // sempre mostrar algo: o iPhone cancela a inscrição de quem recebe push e não mostra nada
  e.waitUntil(self.registration.showNotification(n.title || 'Mirna', {
    body: n.body || '', tag: n.tag, renotify: !!n.tag, icon: '/icon-192.png', badge: '/badge-96.png', data: { url: n.navigate || '/' },
  }));
});
self.addEventListener('notificationclick', e => {
  e.notification.close();
  e.waitUntil(self.clients.matchAll({ type: 'window', includeUncontrolled: true }).then(cs => {
    for (const c of cs) if ('focus' in c) return c.focus();
    return self.clients.openWindow(e.notification.data?.url || '/');
  }));
});
