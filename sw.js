/* Garde le jeu sur l'appareil : ouverture rapide et partie possible sans réseau */
const C='cc-9830179b';
self.addEventListener('install',e=>self.skipWaiting());
self.addEventListener('activate',e=>e.waitUntil((async()=>{for(const k of await caches.keys())if(k!==C){const o=await caches.open(k),n=await caches.open(C);for(const r of await o.keys())if(/\?v=|\/fonts\//.test(r.url)){const x=await o.match(r);if(x)await n.put(r,x)}await caches.delete(k)}await self.clients.claim()})()));
self.addEventListener('fetch',e=>{
  const q=e.request,u=new URL(q.url);
  if(q.method!=='GET'||u.origin!==location.origin||q.headers.has('range'))return;
  const garder=async r=>{if(r&&r.ok&&r.type==='basic'){const c=await caches.open(C);await c.put(q,r.clone())}return r};
  if(/\?v=|\/fonts\/|\/img\//.test(u.href)){e.respondWith(caches.match(q).then(x=>x||fetch(q).then(garder)));return}
  e.respondWith((async()=>{
    const vieux=await caches.match(q,{ignoreSearch:true}),net=fetch(q).then(garder);
    if(!vieux)return net;
    net.catch(()=>{});
    return Promise.race([net.catch(()=>vieux),new Promise(ok=>setTimeout(()=>ok(vieux),4000))]);
  })());
});
