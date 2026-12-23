import { serveSubmitArticle } from "../submit-server.js";
export async function onRequest(context) {
  const url = new URL(context.request.url);
  if (url.pathname === "/api/submit-article") {
    try { return await serveSubmitArticle(context.request, context.env); }
    catch (e) { return new Response(JSON.stringify({ok:false,error:"submit_route_error",message:String(e&&e.message||e)}),{status:500,headers:{"content-type":"application/json"}}); }
  }
  return context.next();
}
