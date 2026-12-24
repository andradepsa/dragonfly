// Dragonfly relay sem aprovacao/login em cada maquina (2026-12-24 18:18 -03).
// Chave so no servidor. 1 chamada em lote por janela de ate 40.
// GitHub: 1 consulta em lote + 1 mutacao em lote. Formato real aceito.
const DISC={Mathematics:'mathematics',Portuguese:'portuguese',English:'english',Chemistry:'chemistry',Physics:'physics',History:'history',Geography:'geography',Biology:'biology',Philosophy:'philosophy',Sociology:'sociology',Literature:'literature','General Knowledge':'general-knowledge','Computer Science':'computer-science',Game:'game'};
const TYPES=['research','review','theoretical','empirical','case-study','opinion','tutorial','educational','science-communication','game-design'];
const SECRET_RE=/(ghp_[A-Za-z0-9]{20,}|github_pat_[A-Za-z0-9_]{20,}|sk-[A-Za-z0-9]{20,}|AKIA[0-9A-Z]{16}|xox[baprs]-[A-Za-z0-9-]{10,}|BEGIN [A-Z ]*PRIVATE KEY)/;
const jr=(o,s=200)=>new Response(JSON.stringify(o),{status:s,headers:{'content-type':'application/json; charset=utf-8','cache-control':'no-store'}});
const words=t=>String(t||'').trim().split(/\s+/).filter(Boolean);
const wc=t=>words(t).length;
const norm=t=>String(t||'').toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g,'');
const sectionText=s=>s&&(s.text||s.body)||'';
async function sha(s){const b=await crypto.subtle.digest('SHA-256',new TextEncoder().encode(s));return [...new Uint8Array(b)].map(x=>x.toString(16).padStart(2,'0')).join('');}
function b64(s){const u=new TextEncoder().encode(s);let o='';for(let i=0;i<u.length;i+=8192)o+=String.fromCharCode(...u.subarray(i,i+8192));return btoa(o);}
function quality(a){
 const secs=Array.isArray(a.sections)?a.sections:[];const body=secs.map(sectionText).join(' ');
 const total=wc(body)+wc(a.abstract);let score=0;const notes=[];
 score+=Math.min(25,total/40);if(total<800)notes.push('texto curto: '+total);
 const refs=Array.isArray(a.references)?a.references:[];
 score+=Math.min(20,refs.length*2.5);if(refs.length<8)notes.push('referencias: '+refs.length);
 const grounded=refs.filter(r=>r&&(r.doi||r.url)).length;
 score+=refs.length?15*grounded/refs.length:0;
 const kw=(Array.isArray(a.keywords)?a.keywords:[]).map(norm);
 const hay=norm((a.title||'')+' '+(a.abstract||'')+' '+body);
 const hit=kw.filter(k=>k&&hay.includes(k)).length;
 score+=kw.length?15*hit/kw.length:0;
 const w=words(norm(body));const sh=new Set();let rep=0;
 for(let i=0;i+7<w.length;i++){const k=w.slice(i,i+8).join(' ');if(sh.has(k))rep++;else sh.add(k);}
 const repRate=w.length?rep/Math.max(1,w.length-7):0;
 score+=Math.max(0,15-150*repRate);if(repRate>0.02)notes.push('repeticao alta');
 const sents=body.split(/[.!?]+/).filter(s=>wc(s)>2);
 const avg=sents.length?wc(body)/sents.length:0;
 score+=avg>=10&&avg<=30?10:avg>0?5:0;
 return {score:Math.round(score*10)/10,notes,words:total};
}
function validate(a){
 const e=[];const err=(field,message)=>e.push({field,message});
 if(!a||typeof a!=='object'||Array.isArray(a))return {errors:[{field:'article',message:'objeto JSON obrigatorio'}],quality:{score:0,notes:[]}};
 if(SECRET_RE.test(JSON.stringify(a)))err('article','conteudo parece conter segredo');
 if(!a.title||wc(a.title)<4)err('title','titulo com pelo menos 4 palavras');
 if(!DISC[a.discipline])err('discipline','disciplina invalida: '+String(a.discipline||''));
 if(!/^[a-z0-9]+(-[a-z0-9]+)*$/.test(a.slug||'')||(a.slug||'').length<8)err('slug','slug invalido');
 const type=String(a.article_type||'').replace(/-article$/,'');
 if(a.article_type&&!TYPES.includes(type))err('article_type','tipo invalido: '+a.article_type);
 if(a.language&&!['en','pt-BR'].includes(a.language))err('language','language en ou pt-BR');
 const author=typeof a.author==='string'?a.author:(a.author&&a.author.name);
 if(!author)err('author','autor obrigatorio');
 const orcid=a.orcid||(a.author&&a.author.orcid);
 if(orcid&&!/^\d{4}-\d{4}-\d{4}-\d{3}[\dX]$/.test(orcid))err('orcid','ORCID fora do formato');
 const aw=wc(a.abstract);if(aw<150||aw>250)err('abstract','resumo 150-250 palavras; tem '+aw);
 if(!Array.isArray(a.keywords)||a.keywords.length<3||a.keywords.length>6)err('keywords','3 a 6 palavras-chave');
 const expected=[['Introduction'],['Theoretical Background'],['Approach','Method'],['Discussion','Development and Discussion','Results and Discussion'],['Conclusion']];
 if(!Array.isArray(a.sections)||a.sections.length!==5)err('sections','exatamente 5 secoes');
 else a.sections.forEach((s,i)=>{
  if(!s||!expected[i].includes(s.title))err('sections['+i+'].title','esperado '+expected[i].join(' ou '));
  const n=wc(sectionText(s));if(n<120)err('sections['+i+'].text','pelo menos 120 palavras; tem '+n);
 });
 if(!Array.isArray(a.references)||a.references.length<5)err('references','pelo menos 5 referencias');
 else a.references.forEach((r,i)=>{
  if(!r||!r.title)err('references['+i+'].title','sem titulo');
  if(!r||!(r.doi||r.url))err('references['+i+']','precisa DOI ou URL');
 });
 const bncc=a.bncc_codes||a.bncc;
 if(bncc){(Array.isArray(bncc)?bncc:[bncc]).forEach((c,i)=>{if(!/^[A-Z]{2}\d{2}[A-Z]{2,3}\d{2,3}$/.test(String(c)))err('bncc['+i+']','fora do padrao: '+c);});}
 const q=quality(a);
 if(!e.length&&q.score<80)err('quality','qualidade '+q.score+'/100 abaixo de 80: '+q.notes.join('; '));
 return {errors:e,quality:q};
}
// Grava na inbox no padrao ORIGINAL do publicador, sem mudar o paper:
// author texto, orcid no topo, sections[].text, titulos exatos por tipo
// (Method/Results and Discussion: research, case-study; Method/Development
// and Discussion: game-design; Approach/Development: demais). Entrada pode
// vir author {name,orcid}, sections[].body, Discussion: forma, nao conteudo.
function normalizeForInbox(a){
 const x=JSON.parse(JSON.stringify(a));
 const type=String(x.article_type||'').replace(/-article$/,'');
 if(type)x.article_type=type;
 if(x.author&&typeof x.author==='object'){if(!x.orcid&&x.author.orcid)x.orcid=x.author.orcid;x.author=x.author.name;}
 const mid=(type==='research'||type==='case-study'||type==='game-design')?'Method':'Approach';
 const disc=(type==='research'||type==='case-study')?'Results and Discussion':'Development and Discussion';
 const titles=['Introduction','Theoretical Background',mid,disc,'Conclusion'];
 x.sections=(x.sections||[]).map((sec,i)=>({title:titles[i],text:sectionText(sec)}));
 if(!x.bncc&&x.bncc_codes)x.bncc=x.bncc_codes;
 delete x.bncc_codes;
 return x;
}
async function graphql(env,query,variables,fetchFn){
 const r=await fetchFn('https://api.github.com/graphql',{method:'POST',
  headers:{authorization:'Bearer '+env.GITHUB_TOKEN,accept:'application/vnd.github+json','content-type':'application/json','user-agent':'dragonfly-relay-sem-aprovacao'},
  body:JSON.stringify({query,variables:variables||{}})});
 const text=await r.text();let json=null;try{json=JSON.parse(text);}catch(_){}
 return {status:r.status,json};
}
async function headsAndInbox(env,repos,fetchFn){
 const parts=repos.map((repo,i)=>'r'+i+':repository(owner:"andradepsa",name:"'+repo+'"){defaultBranchRef{target{oid}} inbox:object(expression:"main:article-inbox"){... on Tree{entries{name}}}}');
 const r=await graphql(env,'query{'+parts.join(' ')+'}',{},fetchFn);
 if(r.status!==200||!r.json||!r.json.data)throw new Error('GitHub consulta em lote falhou ('+r.status+')');
 const out={};
 repos.forEach((repo,i)=>{const d=r.json.data['r'+i];
  if(!d||!d.defaultBranchRef)throw new Error('repo nao lido: '+repo);
  out[repo]={oid:d.defaultBranchRef.target.oid,existing:new Set(((d.inbox&&d.inbox.entries)||[]).map(x=>x.name))};});
 return out;
}
async function deliverBatch(env,byRepo,heads,submitter,fetchFn){
 const repos=Object.keys(byRepo);
 const decl=repos.map((_,i)=>'$i'+i+':CreateCommitOnBranchInput!').join(',');
 const fields=repos.map((_,i)=>'r'+i+':createCommitOnBranch(input:$i'+i+'){commit{oid}}').join(' ');
 const variables={};
 repos.forEach((repo,i)=>{variables['i'+i]={
  branch:{repositoryNameWithOwner:'andradepsa/'+repo,branchName:'main'},
  message:{headline:'article-inbox: '+byRepo[repo].length+' paper(s) via relay sem aprovacao',
           body:'Remetente: '+submitter+'\nRegistro: andradepsageral2@gmail.com, 2026-12-24'},
  fileChanges:{additions:byRepo[repo].map(x=>({path:'article-inbox/'+x.a.slug+'.json',contents:b64(x.content)}))},
  expectedHeadOid:heads[repo].oid};});
 const r=await graphql(env,'mutation('+decl+'){'+fields+'}',variables,fetchFn);
 const delivered=[];const failed=[];
 repos.forEach((repo,i)=>{
  const commit=r.json&&r.json.data&&r.json.data['r'+i]&&r.json.data['r'+i].commit;
  if(r.status===200&&commit&&commit.oid)byRepo[repo].forEach(x=>delivered.push({slug:x.a.slug,discipline:x.a.discipline,repo,path:'article-inbox/'+x.a.slug+'.json',commit:commit.oid}));
  else{const msg=(r.json&&r.json.errors&&r.json.errors.map(e=>e.message).join('; '))||('GitHub mutacao em lote falhou ('+r.status+')');
   byRepo[repo].forEach(x=>failed.push({slug:x.a.slug,repo,error:msg.slice(0,300)}));}
 });
 return {delivered,failed};
}
export async function serveSubmitArticle(request,env,fetchFn=fetch){
 const url=new URL(request.url);
 if(request.method==='GET')return jr({ok:true,service:'dragonfly-relay-sem-aprovacao',version:'2026-12-24 21:00 America/Sao_Paulo',configured:!!env.GITHUB_TOKEN,login_approval_required:false,relay_calls_per_window:1,github_calls_per_batch_max:2,limit:40,window_seconds:300,disciplines:Object.keys(DISC)});
 if(request.method!=='POST')return jr({ok:false,error:'metodo nao permitido'},405);
 const origin=request.headers.get('origin');
 const allowed=new Set([url.origin,'https://andradepsa.github.io','https://d-fly.pages.dev']);
 if(origin&&!allowed.has(origin))return jr({ok:false,error:'origem nao permitida'},403);
 let raw;
 if((request.headers.get('content-encoding')||'').includes('gzip')){
  const buf=await request.arrayBuffer();
  if(buf.byteLength>2097152)return jr({ok:false,error:'lote grande demais (max. 2 MB)'},413);
  try{raw=await new Response(new Blob([buf]).stream().pipeThrough(new DecompressionStream('gzip'))).text();}
  catch(_){return jr({ok:false,error:'gzip invalido'},400);}
  if(raw.length>16777216)return jr({ok:false,error:'lote descompactado grande demais'},413);
 }else{
  raw=await request.text();
  if(raw.length>2097152)return jr({ok:false,error:'lote grande demais (max. 2 MB)'},413);
 }
 let body;try{body=JSON.parse(raw);}catch(_){return jr({ok:false,errors:[{field:'body',message:'JSON invalido'}]},400);}
 const submitter=String(body.submitter||'').trim();const articles=body.articles;const dry=!!body.dry_run;
 const headErr=[];
 if(submitter.length<3||submitter.length>120)headErr.push({field:'submitter',message:'identifique a IA/remetente'});
 if(!Array.isArray(articles)||!articles.length||articles.length>40)headErr.push({field:'articles',message:'1 a 40 papers, 1 chamada por janela'});
 if(headErr.length)return jr({ok:false,relay_calls:1,github_calls:0,errors:headErr},400);
 const seen=new Set();
 const checked=articles.map((a,i)=>{const v=validate(a);
  const errs=v.errors.map(x=>({index:i,slug:a&&a.slug||null,...x}));
  const key=(a&&a.discipline)+'/'+(a&&a.slug);
  if(seen.has(key))errs.push({index:i,slug:a.slug,field:'slug',message:'slug repetido no lote'});
  seen.add(key);return {a,errs,quality:v.quality};});
 const errors=checked.flatMap(x=>x.errs);
 if(errors.length)return jr({ok:false,dry_run:dry,relay_calls:1,github_calls:0,errors,quality:checked.map(x=>({slug:x.a&&x.a.slug,score:x.quality.score,notes:x.quality.notes}))},422);
 if(!env.GITHUB_TOKEN)return jr({ok:false,relay_calls:1,github_calls:0,error:'relay sem chave escondida no servidor'},503);
 const repos=[...new Set(checked.map(x=>'dragonfly-'+DISC[x.a.discipline]))];
 let heads;
 try{heads=await headsAndInbox(env,repos,fetchFn);}
 catch(err){return jr({ok:false,relay_calls:1,github_calls:1,error:String(err&&err.message||err)},502);}
 const fresh=[];const already=[];
 for(const x of checked){const repo='dragonfly-'+DISC[x.a.discipline];
  if(heads[repo].existing.has(x.a.slug+'.json'))already.push({slug:x.a.slug,discipline:x.a.discipline,repo,path:'article-inbox/'+x.a.slug+'.json',already_in_inbox:true});
  else fresh.push({...x,repo,content:JSON.stringify(normalizeForInbox(x.a),null,2)+'\n'});}
 if(dry)return jr({ok:true,dry_run:true,relay_calls:1,github_calls:1,message:'teste seco aprovado',articles:checked.map(x=>({slug:x.a.slug,discipline:x.a.discipline,already_in_inbox:already.some(y=>y.slug===x.a.slug),quality:x.quality.score}))});
 if(!fresh.length)return jr({ok:true,relay_calls:1,github_calls:1,delivered:already,failed:[],message:'ja estava na fila; nada duplicado'});
 if(!env.DB)return jr({ok:false,relay_calls:1,github_calls:1,error:'banco do limite indisponivel'},503);
 const batchId=await sha(submitter+'\n'+JSON.stringify(articles));
 await env.DB.prepare('CREATE TABLE IF NOT EXISTS dg_submit_rate(k TEXT,w INTEGER,n INTEGER,PRIMARY KEY(k,w))').run();
 await env.DB.prepare('CREATE TABLE IF NOT EXISTS dg_submit_log(id TEXT PRIMARY KEY,state TEXT,result TEXT,created INTEGER)').run();
 const prev=await env.DB.prepare('SELECT state,result FROM dg_submit_log WHERE id=?').bind(batchId).first();
 if(prev&&prev.state==='done')return jr({...JSON.parse(prev.result),duplicate_retry:true,relay_calls:1,github_calls:1});
 if(!prev){
  const w=Math.floor(Date.now()/300000);const n=fresh.length;
  const ip=request.headers.get('x-nf-client-connection-ip')||request.headers.get('cf-connecting-ip')||'sem-ip';
  for(const [k,limit] of [['sub:'+await sha(submitter.toLowerCase()),40],['ip:'+await sha(ip),250]]){
   const row=await env.DB.prepare('INSERT INTO dg_submit_rate(k,w,n) VALUES(?,?,?) ON CONFLICT(k,w) DO UPDATE SET n=n+excluded.n WHERE dg_submit_rate.n+excluded.n<=? RETURNING n').bind(k,w,n,limit).first();
   if(!row)return jr({ok:false,relay_calls:1,github_calls:1,error:'limite: 40 no total a cada 5 minutos por IA',retry_after_seconds:300-Math.floor(Date.now()/1000)%300},429);
  }
  await env.DB.prepare('INSERT OR IGNORE INTO dg_submit_log(id,state,result,created) VALUES(?,?,?,?)').bind(batchId,'reserved',null,Date.now()).run();
 }
 const byRepo={};fresh.forEach(x=>{(byRepo[x.repo]=byRepo[x.repo]||[]).push(x);});
 let outcome;
 try{outcome=await deliverBatch(env,byRepo,heads,submitter,fetchFn);}
 catch(err){outcome={delivered:[],failed:fresh.map(x=>({slug:x.a.slug,repo:x.repo,error:String(err&&err.message||err).slice(0,300)}))};}
 const result={ok:!outcome.failed.length,relay_calls:1,github_calls:2,batch:batchId.slice(0,16),
  delivered:[...outcome.delivered,...already],failed:outcome.failed,
  message:outcome.failed.length?'parte falhou; repita o MESMO lote na proxima janela':'entregue na article-inbox em 1 chamada ao relay'};
 if(!outcome.failed.length)await env.DB.prepare('UPDATE dg_submit_log SET state=?,result=? WHERE id=?').bind('done',JSON.stringify(result),batchId).run();
 return jr(result,outcome.failed.length?207:200);
}
