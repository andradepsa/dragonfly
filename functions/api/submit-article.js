export async function onRequest(context) {
  try { const m = await import("../_submit-server.js"); return await m.serveSubmitArticle(context.request, context.env); }
  catch (e) { return new Response(JSON.stringify({ok:false,error:"submit_route_error",message:String(e&&e.stack||e)}),{status:500,headers:{"content-type":"application/json"}}); }
}
