export function onRequest() { return new Response(JSON.stringify({ok:true,ping:"pong"}),{headers:{"content-type":"application/json"}}); }

