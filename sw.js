const C = 'en-site-v1';
self.addEventListener('install', () => self.skipWaiting());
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
      return fb || new Response('غير متاح من غير إنترنت', { status: 504, headers: { 'content-type': 'text/plain; charset=utf-8' } });
    }
  })());
});
