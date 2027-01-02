/* Morocco Everything: service worker خفيف للسرعة والشبكات الضعيفة */
const V = "mora-v1";
const CORE = ["/", "/market/", "/discover/", "/theme.css", "/tabbar.js", "/lang.js", "/assistant.js", "/welcome.js", "/config.js", "/favicon.svg", "/icons/icon-192.png"];
self.addEventListener("install", e => { e.waitUntil(caches.open(V).then(c => c.addAll(CORE)).catch(() => {})); self.skipWaiting(); });
self.addEventListener("activate", e => { e.waitUntil(caches.keys().then(ks => Promise.all(ks.filter(k => k !== V).map(k => caches.delete(k)))).then(() => self.clients.claim())); });
self.addEventListener("fetch", e => {
  const r = e.request, u = new URL(r.url);
  if (r.method !== "GET" || u.origin !== location.origin || u.pathname.startsWith("/api/") || u.pathname.startsWith("/admin")) return;
  const isPage = r.mode === "navigate" || (r.headers.get("accept") || "").includes("text/html") || /\.(js|css|json|webmanifest)$/.test(u.pathname);
  if (isPage) {
    // الصفحات: الشبكة أولاً (باش يبان الجديد)، والكاش إلا طاحت الشبكة
    e.respondWith(fetch(r).then(res => { const cp = res.clone(); caches.open(V).then(c => c.put(r, cp)); return res; }).catch(() => caches.match(r).then(m => m || (r.mode === "navigate" ? caches.match("/") : undefined))));
    return;
  }
  // الصور والملفات: الكاش أولاً مع تحديث فالخلفية
  e.respondWith(caches.match(r).then(m => {
    const net = fetch(r).then(res => { if (res.ok) { const cp = res.clone(); caches.open(V).then(c => c.put(r, cp)); } return res; }).catch(() => m);
    return m || net;
  }));
});
