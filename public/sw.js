const CACHE = 'omni-v2'
const BASE = self.registration.scope

self.addEventListener('install', e => e.waitUntil((async () => {
  const cache = await caches.open(CACHE)
  const res = await fetch(BASE, { cache: 'reload' })
  const html = await res.clone().text()
  await cache.put(BASE, res)
  const assets = [...html.matchAll(/(?:src|href)="([^"]*assets\/[^"]+)"/g)].map(m => m[1])
  await cache.addAll(assets)
  await self.skipWaiting()
})()))

self.addEventListener('activate', e => e.waitUntil((async () => {
  for (const key of await caches.keys()) if (key.startsWith('omni-') && key !== CACHE) await caches.delete(key)
  await self.clients.claim()
})()))

self.addEventListener('fetch', e => {
  const { request } = e
  const url = new URL(request.url)
  if (request.method !== 'GET' || !url.href.startsWith(BASE) || url.pathname.includes('/downloads/')) return
  const fresh = async () => {
    const res = await fetch(request)
    if (res.ok) (await caches.open(CACHE)).put(request, res.clone())
    return res
  }
  const old = () => caches.match(request, { ignoreVary: true })
  if (request.mode === 'navigate' || url.pathname.endsWith('announcements.json'))
    e.respondWith(fresh().catch(async () => (await old()) || caches.match(BASE)))
  else
    e.respondWith(old().then(hit => hit || fresh()))
})
