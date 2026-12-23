export default async () => new Response(JSON.stringify({ok:true,ping:"pong",configured:!!process.env.GITHUB_TOKEN}),{headers:{"content-type":"application/json"}});

