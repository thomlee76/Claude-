// This app moved. Remove the old offline copy and reload to the new address.
self.addEventListener('install', function(){ self.skipWaiting(); });
self.addEventListener('activate', function(e){
  e.waitUntil((async function(){
    await self.registration.unregister();
    var cs = await self.clients.matchAll({type:'window'}); cs.forEach(function(c){ c.navigate(c.url); });
  })());
});
