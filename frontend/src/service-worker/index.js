// Service worker della PWA (Area 3 – PWA/deploy).
// SvelteKit lo registra da solo. Strategia minima:
//  - i file del build (JS, CSS, icone) vanno in cache all'installazione → l'app si apre anche offline;
//  - le chiamate /api e /ws NON passano mai dalla cache: i dati devono essere sempre freschi.
import { self as sw } from '$app/service-worker';
import { immutable, assets } from '$app/manifest';
import { version } from '$app/env';

const CACHE = `cache-${version}`;
const ASSETS = [...immutable, ...assets].map((f) => `/${f.path.replace(/^\//, '')}`);

sw.addEventListener('install', (event) => {
	event.waitUntil(
		caches.open(CACHE).then(async (cache) => {
			await cache.addAll(ASSETS);
			// index.html esiste solo dopo il build (in sviluppo si ignora l'errore)
			await cache.add('/index.html').catch(() => {});
		})
	);
});

sw.addEventListener('activate', (event) => {
	event.waitUntil(
		caches.keys().then((keys) => Promise.all(keys.filter((k) => k !== CACHE).map((k) => caches.delete(k))))
	);
});

sw.addEventListener('fetch', (event) => {
	if (event.request.method !== 'GET') return;
	const url = new URL(event.request.url);
	if (url.origin !== location.origin || url.pathname.startsWith('/api') || url.pathname.startsWith('/ws')) return;

	event.respondWith(
		(async () => {
			const cache = await caches.open(CACHE);
			if (ASSETS.includes(url.pathname)) {
				const cached = await cache.match(url.pathname);
				if (cached) return cached;
			}
			try {
				return await fetch(event.request);
			} catch {
				// Offline: per le pagine restituisce la shell dell'app (index.html).
				return (await cache.match('/index.html')) ?? Response.error();
			}
		})()
	);
});
