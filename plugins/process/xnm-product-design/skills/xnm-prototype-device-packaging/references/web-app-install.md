# Installing a prototype as a web app

Three small files next to the prototype turn it into something that installs from the browser, opens full screen and starts without a network. Serve the folder over HTTPS; installation and service workers do not work from a file opened directly or over plain HTTP (except on `localhost`).

Folder:
```
index.html            the prototype
manifest.webmanifest
sw.js
icon-192.png
icon-512.png
```

`manifest.webmanifest`:
```json
{
  "name": "Refund prototype B",
  "short_name": "Prototype",
  "start_url": "./index.html",
  "scope": "./",
  "display": "standalone",
  "orientation": "portrait",
  "background_color": "#ffffff",
  "theme_color": "#ffffff",
  "icons": [
    { "src": "icon-192.png", "sizes": "192x192", "type": "image/png" },
    { "src": "icon-512.png", "sizes": "512x512", "type": "image/png" }
  ]
}
```
Use `"display": "fullscreen"` to hide the status bar as well, where the platform supports it.

In the `<head>` of `index.html`:
```html
<link rel="manifest" href="manifest.webmanifest">
<meta name="apple-mobile-web-app-capable" content="yes">
<link rel="apple-touch-icon" href="icon-192.png">
<meta name="robots" content="noindex">
```
and before `</body>`:
```html
<script>if ('serviceWorker' in navigator) navigator.serviceWorker.register('sw.js');</script>
```

`sw.js`, which stores every file at installation and then answers from that store:
```
const CACHE = 'prototype-refund-b';            // change this name for every build
const FILES = ['./', './index.html', './manifest.webmanifest', './icon-192.png', './icon-512.png'];
self.addEventListener('install', e => { e.waitUntil(caches.open(CACHE).then(c => c.addAll(FILES))); self.skipWaiting(); });
self.addEventListener('activate', e => {
  e.waitUntil(caches.keys().then(keys => Promise.all(keys.filter(k => k !== CACHE).map(k => caches.delete(k)))));
  self.clients.claim();
});
self.addEventListener('fetch', e => { e.respondWith(caches.match(e.request, { ignoreSearch: true }).then(hit => hit || fetch(e.request))); });
```

Install and prove it:
1. Open the HTTPS address on the device. On iPhone and iPad use Safari and choose Share, then Add to Home Screen. On Android use Chrome and choose Install app or Add to Home screen.
2. Open the prototype from its icon once while online.
3. Turn on aeroplane mode, close the prototype fully, open it from its icon and complete one task.
4. For a new build, change the `CACHE` name, publish, open the prototype online once, close it and open it again; check the build name on the info screen.

What to expect:
- Data kept by the page (the log, if you store it) belongs to the installed app on that device; export it before removing the app.
- An installed web app cannot use every native feature. If the test needs one that is missing on the target system, go to the wrapped native app.
