// Paradigm service worker: lets the installed app open offline.
// The page is fetched from the network first, so a new release shows as soon as you're online;
// library files never change for a given path, so they are served from the cache.
const VERSION = 'v6.00';
const CACHE = 'paradigm-' + VERSION;
const CORE = [
  './', './index.html', './manifest.webmanifest',
  '../brand/app-icon-192.png', '../brand/app-icon-512.png', '../brand/app-icon-maskable-512.png', '../brand/app-icon-rounded.svg',
  '../vendor/inter-4/Inter-Regular.woff', '../vendor/inter-4/Inter-SemiBold.woff', '../vendor/inter-4/InterDisplay-SemiBold.woff',
  '../vendor/three-r187/build/three.module.js',
  '../vendor/three-r187/build/three.core.js',
  '../vendor/three-r187/examples/jsm/controls/OrbitControls.js',
  '../vendor/three-r187/examples/jsm/loaders/GLTFLoader.js',
  '../vendor/three-r187/examples/jsm/utils/BufferGeometryUtils.js',
  '../vendor/three-r187/examples/jsm/utils/SkeletonUtils.js',
  '../vendor/three-r187/examples/jsm/loaders/OBJLoader.js',
  '../vendor/three-r187/examples/jsm/loaders/MTLLoader.js',
  '../vendor/three-r187/examples/jsm/loaders/FBXLoader.js',
  '../vendor/three-r187/examples/jsm/libs/fflate.module.js',
  '../vendor/three-r187/examples/jsm/curves/NURBSCurve.js',
  '../vendor/three-r187/examples/jsm/curves/NURBSUtils.js',
  '../vendor/three-r187/examples/jsm/loaders/STLLoader.js',
  '../vendor/three-r187/examples/jsm/loaders/PLYLoader.js',
  '../vendor/three-r187/examples/jsm/loaders/TGALoader.js',
  '../vendor/jszip-3.10.1/jszip.min.js',
];

self.addEventListener('install', e => {
  e.waitUntil(caches.open(CACHE).then(c => c.addAll(CORE)).then(() => self.skipWaiting()));
});

self.addEventListener('activate', e => {
  e.waitUntil(caches.keys()
    .then(keys => Promise.all(keys.filter(k => k.startsWith('paradigm-') && k !== CACHE).map(k => caches.delete(k))))
    .then(() => self.clients.claim()));
});

self.addEventListener('fetch', e => {
  const req = e.request, url = new URL(req.url);
  if (req.method !== 'GET' || url.origin !== location.origin) return;
  const fixed = /\/(vendor|brand|samples)\//.test(url.pathname);
  if (fixed) {
    // Libraries, icons and sample models: cache first. Decoders (Draco, Meshopt, KTX2) are cached the first time they are used.
    e.respondWith(caches.match(req).then(hit => hit || fetch(req).then(res => {
      if (res.ok) { const copy = res.clone(); caches.open(CACHE).then(c => c.put(req, copy)); }
      return res;
    })));
  } else if (url.pathname.startsWith(new URL('./', self.registration.scope).pathname)) {
    // The app itself: network first, so updates arrive; the cached copy when offline.
    e.respondWith(fetch(req).then(res => {
      if (res.ok) { const copy = res.clone(); caches.open(CACHE).then(c => c.put(req, copy)); }
      return res;
    }).catch(() => caches.match(req).then(hit => hit || caches.match('./index.html'))));
  }
});
