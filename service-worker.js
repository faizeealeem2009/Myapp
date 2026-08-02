const CACHE_NAME = "student-registration-v2";
const APP_FILES = [
  "./mobile_registration_form.html",
  "./manifest.webmanifest",
  "./icon.svg"
];

self.addEventListener("install", event => {
  event.waitUntil(
    caches.open(CACHE_NAME).then(cache => cache.addAll(APP_FILES))
  );
  self.skipWaiting();
});

self.addEventListener("activate", event => {
  event.waitUntil(
    caches.keys().then(keys => Promise.all(
      keys.filter(key => key !== CACHE_NAME).map(key => caches.delete(key))
    ))
  );
  self.clients.claim();
});

// Listen for messages from the page to support skipWaiting
self.addEventListener('message', event => {
  if (!event.data) return;
  if (event.data === 'skipWaiting') self.skipWaiting();
});

// Network-first strategy: try network, fall back to cache.
self.addEventListener("fetch", event => {
  if (event.request.method !== "GET") return;
  const requestUrl = new URL(event.request.url);

  // For same-origin navigation requests (HTML), prefer network but fallback to cached shell.
  if (requestUrl.origin === location.origin && (event.request.mode === 'navigate' || (event.request.headers.get('accept') || '').includes('text/html'))) {
    event.respondWith(
      fetch(event.request).then(response => {
        const copy = response.clone();
        caches.open(CACHE_NAME).then(cache => cache.put(event.request, copy));
        return response;
      }).catch(() => caches.match('./mobile_registration_form.html'))
    );
    return;
  }

  // For other same-origin requests use network-first with cache fallback
  if (requestUrl.origin === location.origin) {
    event.respondWith(
      fetch(event.request).then(response => {
        const copy = response.clone();
        caches.open(CACHE_NAME).then(cache => cache.put(event.request, copy));
        return response;
      }).catch(() => caches.match(event.request))
    );
    return;
  }

  // Cross-origin requests: try network, fallback to cache
  event.respondWith(
    fetch(event.request).catch(() => caches.match(event.request))
  );
});
