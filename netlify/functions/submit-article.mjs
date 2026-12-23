import { serveSubmitArticle } from "../../functions/api/submit-article-server.js";
export default async (req, context) => {
  try { return await serveSubmitArticle(req, process.env); }
  catch (e) { return new Response(JSON.stringify({ok:false,error:"submit_route_error",message:String(e&&e.stack||e)}),{status:500,headers:{"content-type":"application/json"}}); }
};
