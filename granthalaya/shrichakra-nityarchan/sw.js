/* पुराना — अब /sw.js पूरा ग्रंथालय ऑफलाइन सँभालता है */
self.addEventListener('install',()=>self.skipWaiting());
self.addEventListener('activate',e=>e.waitUntil(self.registration.unregister()));
