// @ts-nocheck
import { serveSubmitArticle } from "../functions/api/submit-article-server.js";
Deno.serve(async (req) => {
  const url = new URL(req.url);
  if (url.pathname === "/api/ping") return Response.json({ok:true,ping:"pong",configured:!!Deno.env.get("GITHUB_TOKEN")});
  if (url.pathname === "/api/submit-article") {
    try { return await serveSubmitArticle(req, Deno.env.toObject()); }
    catch (e) { return Response.json({ok:false,error:"submit_route_error",message:String(e&&e.stack||e)},{status:500}); }
  }
  const html = await fetch("https://raw.githubusercontent.com/andradepsa/dragonfly/teste-envio-20261223/submit.html").then(r=>r.text());
  return new Response(html,{headers:{"content-type":"text/html; charset=utf-8"}});
});
