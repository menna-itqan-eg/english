const C = 'en-site-v8';
self.addEventListener('install', () => {
  self.skipWaiting();
  caches.open(C).then(c => Promise.all(
    ['./manifest.json', './icons/icon-192.png', './icons/icon-512.png', './icons/apple-touch-icon.png']
      .map(u => c.add(new Request(u, { cache: 'reload' })).catch(() => {}))));
});
self.addEventListener('activate', e => {
  e.waitUntil(caches.keys()
    .then(ks => Promise.all(ks.filter(k => k !== C).map(k => caches.delete(k))))
    .then(() => self.clients.claim()));
});
self.addEventListener('fetch', e => {
  const req = e.request;
  if (req.method !== 'GET') return;
  let u; try { u = new URL(req.url); } catch (err) { return; }
  if (u.origin !== location.origin) return;
  e.respondWith((async () => {
    const c = await caches.open(C);
    const hit = await c.match(req, { ignoreSearch: false });
    if (hit) {
      fetch(req).then(r => { if (r && r.status === 200) c.put(req, r.clone()); }).catch(() => {});
      return hit;
    }
    try {
      const r = await fetch(req);
      if (r && r.status === 200) c.put(req, r.clone());
      return r;
    } catch (err) {
      const fb = await c.match('index.html') || await c.match('./');
      return fb || new Response('Not available offline', { status: 504, headers: { 'content-type': 'text/plain; charset=utf-8' } });
    }
  })());
});
