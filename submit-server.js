// Dragonfly: novo envio pelo servidor (2026-12-23). Caminho antigo intacto.
// A chave do GitHub vive SO no segredo GITHUB_TOKEN do Pages d-fly.
const DISC={Mathematics:'mathematics',Portuguese:'portuguese',English:'english',Chemistry:'chemistry',Physics:'physics',History:'history',Geography:'geography',Biology:'biology',Philosophy:'philosophy',Sociology:'sociology',Literature:'literature','General Knowledge':'general-knowledge','Computer Science':'computer-science',Game:'game'};
const TYPES=['research','review','theoretical','empirical','case-study','opinion','tutorial','educational','science-communication','game-design'];
const SECTIONS=[['Introduction'],['Theoretical Background'],['Approach','Method'],['Discussion','Development and Discussion','Results and Discussion'],['Conclusion']]; // Method vale como Approach (padrao real, correcao 2026-12-24)
const SECRET_RE=/(ghp_[A-Za-z0-9]{20,}|github_pat_[A-Za-z0-9_]{20,}|sk-[A-Za-z0-9]{20,}|AKIA[0-9A-Z]{16}|xox[baprs]-[A-Za-z0-9-]{10,}|BEGIN [A-Z ]*PRIVATE KEY)/;
const jr=(o,s=200)=>new Response(JSON.stringify(o),{status:s,headers:{'content-type':'application/json; charset=utf-8','cache-control':'no-store'}});
const words=t=>String(t||'').trim().split(/\s+/).filter(Boolean);
const wc=t=>words(t).length;
const norm=t=>String(t||'').toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g,'');
async function sha(s){const b=await crypto.subtle.digest('SHA-256',new TextEncoder().encode(s));return [...new Uint8Array(b)].map(x=>x.toString(16).padStart(2,'0')).join('');}
function b64(s){const u=new TextEncoder().encode(s);let o='';for(let i=0;i<u.length;i+=8192)o+=String.fromCharCode(...u.subarray(i,i+8192));return btoa(o);}
function quality(a){
const secs=Array.isArray(a.sections)?a.sections:[];
const body=secs.map(s=>s&&s.body||'').join(' ');
const total=wc(body)+wc(a.abstract);
let score=0;const notes=[];
score+=Math.min(25,total/40);if(total<800)notes.push('texto curto: '+total+' palavras');
const refs=Array.isArray(a.references)?a.references:[];
score+=Math.min(20,refs.length*2.5);if(refs.length<8)notes.push('referências: '+refs.length);
const grounded=refs.filter(r=>r&&(r.doi||r.url)).length;
score+=refs.length?15*grounded/refs.length:0;if(grounded<refs.length)notes.push('referências sem DOI/URL: '+(refs.length-grounded));
const kw=(Array.isArray(a.keywords)?a.keywords:[]).map(norm);
const hay=norm((a.title||'')+' '+(a.abstract||'')+' '+body);
const hit=kw.filter(k=>k&&hay.includes(k)).length;
score+=kw.length?15*hit/kw.length:0;if(hit<kw.length)notes.push('palavras-chave fora do texto: '+(kw.length-hit));
const w=words(norm(body));const sh=new Set();let rep=0;
for(let i=0;i+7<w.length;i++){const k=w.slice(i,i+8).join(' ');if(sh.has(k))rep++;else sh.add(k);}
const repRate=w.length?rep/Math.max(1,w.length-7):0;
score+=Math.max(0,15-150*repRate);if(repRate>0.02)notes.push('repetição alta');
const sents=body.split(/[.!?]+/).filter(s=>wc(s)>2);
const avg=sents.length?wc(body)/sents.length:0;
score+=avg>=10&&avg<=30?10:avg>0?5:0;if(avg&&(avg<10||avg>30))notes.push('frases médias de '+avg.toFixed(1)+' palavras');
return {score:Math.round(score*10)/10,notes,words:total};
}
function validate(a,bases){
const e=[];const err=(f,m)=>e.push({field:f,message:m});
if(!a||typeof a!=='object'||Array.isArray(a))return {errors:[{field:'article',message:'artigo deve ser um objeto JSON'}],quality:{score:0,notes:[]}};
if(SECRET_RE.test(JSON.stringify(a)))err('article','conteúdo parece conter segredo/chave; remova antes de enviar');
if(!a.title||wc(a.title)<4)err('title','título obrigatório com pelo menos 4 palavras');
if(!DISC[a.discipline])err('discipline','disciplina inválida: '+String(a.discipline||'(vazia)')+'; use uma das 14 disciplinas Dragonfly');
if(!/^[a-z0-9]+(-[a-z0-9]+)*$/.test(a.slug||'')||(a.slug||'').length<8)err('slug','slug inválido: use minúsculas, números e hífens, com pelo menos 8 caracteres');
const type=String(a.article_type||'').replace(/-article$/,'');
if(a.article_type&&!TYPES.includes(type))err('article_type','tipo inválido: '+a.article_type);
if(a.language&&!['en','pt-BR'].includes(a.language))err('language','language deve ser en ou pt-BR');
const author=a.author&&a.author.name||(Array.isArray(a.authors)&&a.authors[0]&&a.authors[0].name);
if(!author)err('author','autor obrigatório (author.name)');
const orcid=a.author&&a.author.orcid||(Array.isArray(a.authors)&&a.authors[0]&&a.authors[0].orcid);
if(orcid&&!/^\d{4}-\d{4}-\d{4}-\d{3}[\dX]$/.test(orcid))err('author.orcid','ORCID fora do formato 0000-0000-0000-0000');
const aw=wc(a.abstract);
if(aw<150||aw>250)err('abstract','resumo deve ter 150-250 palavras; tem '+aw);
if(!Array.isArray(a.keywords)||a.keywords.length<3||a.keywords.length>6)err('keywords','palavras-chave: informe de 3 a 6');
if(!Array.isArray(a.sections)||a.sections.length!==5)err('sections','são exigidas exatamente 5 seções: '+SECTIONS.map(x=>x.join(' ou ')).join(', '));
else a.sections.forEach((s,i)=>{
if(!s||!SECTIONS[i].includes(s.title))err('sections['+i+'].title','esperado '+SECTIONS[i].join(' ou ')+', recebido '+String(s&&s.title||''));
const n=wc(s&&s.body);if(n<120)err('sections['+i+'].body','seção '+SECTIONS[i][0]+' deve ter pelo menos 120 palavras; tem '+n);
});
if(!Array.isArray(a.references)||a.references.length<5)err('references','referências: informe pelo menos 5');
else a.references.forEach((r,i)=>{
if(!r||!r.title)err('references['+i+'].title','referência sem título');
if(!r||!(r.doi||r.url))err('references['+i+']','referência precisa de DOI ou URL');
if(r&&r.year&&(+r.year<1500||+r.year>2100))err('references['+i+'].year','ano inválido: '+r.year);
});
const tb=a.theoretical_base;
if(tb!==undefined){
if(!Array.isArray(tb)||!tb.length)err('theoretical_base','base teórica deve ser lista com pelo menos 1 fonte');
else{
const known=new Set();
const all=bases&&bases.discipline_bases?Object.values(bases.discipline_bases).flat():[];
all.forEach(x=>{if(x){known.add(norm(x.database));known.add(norm(x.source));known.add(norm(x.domain));}});
tb.forEach((x,i)=>{const k=norm(x&&(x.database||x.source||x.domain||x));
if(known.size&&k&&![...known].some(v=>v&&(k.includes(v)||v.includes(k))))err('theoretical_base['+i+']','fonte não reconhecida: '+String(x&&(x.database||x.source||x.domain)||x));});
}}
const bncc=a.bncc_codes||a.bncc;
if(bncc!==undefined){const arr=Array.isArray(bncc)?bncc:[bncc];
arr.forEach((c,i)=>{if(!/^(EF|EM)\d{2}[A-Z]{2}\d{2}$/.test(String(c)))err('bncc_codes['+i+']','código BNCC fora do padrão: '+c);});}
const q=quality(a);
if(!e.length&&q.score<80)err('quality','qualidade estimada '+q.score+'/100 abaixo do mínimo do servidor (80; publicador exige 85): '+q.notes.join('; '));
return {errors:e,quality:q};
}
async function gh(env,path,opt={}){
const r=await fetch('https://api.github.com'+path,{...opt,headers:{authorization:'Bearer '+env.GITHUB_TOKEN,accept:'application/vnd.github+json','x-github-api-version':'2022-11-28','user-agent':'dragonfly-submit-server',...(opt.headers||{})}});
const t=await r.text();let j=null;try{j=JSON.parse(t);}catch(_){}
return {status:r.status,json:j,text:t};
}
async function existing(env,repo,path){
if(env.GITHUB_TOKEN){const r=await gh(env,'/repos/andradepsa/'+repo+'/contents/'+path);
if(r.status===200&&r.json&&r.json.content)return atob(r.json.content.replace(/\n/g,''));
return null;}
const r=await fetch('https://raw.githubusercontent.com/andradepsa/'+repo+'/main/'+path);
return r.ok?await r.text():null;
}
async function deliver(env,repo,items,submitter){
const ref=await gh(env,'/repos/andradepsa/'+repo+'/git/ref/heads/main');
if(ref.status!==200)throw new Error('GitHub: não li a branch main de '+repo+' ('+ref.status+')');
const head=ref.json.object.sha;
const commit=await gh(env,'/repos/andradepsa/'+repo+'/git/commits/'+head);
const tree=[];
for(const it of items){
const blob=await gh(env,'/repos/andradepsa/'+repo+'/git/blobs',{method:'POST',body:JSON.stringify({content:b64(it.content),encoding:'base64'})});
if(blob.status!==201)throw new Error('GitHub: blob falhou para '+it.slug+' ('+blob.status+')');
tree.push({path:'article-inbox/'+it.slug+'.json',mode:'100644',type:'blob',sha:blob.json.sha});
}
const tr=await gh(env,'/repos/andradepsa/'+repo+'/git/trees',{method:'POST',body:JSON.stringify({base_tree:commit.json.tree.sha,tree})});
if(tr.status!==201)throw new Error('GitHub: tree falhou em '+repo+' ('+tr.status+')');
const cm=await gh(env,'/repos/andradepsa/'+repo+'/git/commits',{method:'POST',body:JSON.stringify({message:'article-inbox: '+items.length+' paper(s) via submit.html (novo envio) - '+submitter,tree:tr.json.sha,parents:[head]})});
if(cm.status!==201)throw new Error('GitHub: commit falhou em '+repo+' ('+cm.status+')');
const up=await gh(env,'/repos/andradepsa/'+repo+'/git/refs/heads/main',{method:'PATCH',body:JSON.stringify({sha:cm.json.sha,force:false})});
if(up.status!==200)throw new Error('GitHub: push recusado em '+repo+' ('+up.status+'); tente de novo, sem duplicar');
return cm.json.sha;
}
export async function serveSubmitArticle(request,env){
const url=new URL(request.url);
if(request.method==='GET')return jr({ok:true,service:'dragonfly-submit-article',configured:!!env.GITHUB_TOKEN,limit:50,window_seconds:300,disciplines:Object.keys(DISC)});
if(request.method!=='POST')return jr({ok:false,error:'método não permitido'},405);
const origin=request.headers.get('origin');
if(origin&&new URL(origin).host!==url.host)return jr({ok:false,error:'origem não permitida; envie pela página Dragonfly'},403);
const raw=await request.text();
if(raw.length>2097152)return jr({ok:false,error:'lote grande demais (máx. 2 MB)'},413);
let body;try{body=JSON.parse(raw);}catch(_){return jr({ok:false,errors:[{field:'body',message:'JSON inválido'}]},400);}
const submitter=String(body.submitter||'').trim();
const articles=body.articles;
const dry=!!body.dry_run;
const headErr=[];
if(submitter.length<3||submitter.length>120)headErr.push({field:'submitter',message:'identifique a IA/remetente (3-120 caracteres) para o limite de 50 a cada 5 minutos'});
if(!Array.isArray(articles)||!articles.length||articles.length>50)headErr.push({field:'articles',message:'envie de 1 a 50 papers por lote (limite vigente: 50 no total a cada 5 minutos por IA)'});
if(headErr.length)return jr({ok:false,errors:headErr},400);
let bases=null;
try{const r=await env.ASSETS.fetch(new URL('/theoretical-base-sources.json',url));if(r.ok)bases=await r.json();}catch(_){}
const seen=new Set();const checked=articles.map((a,i)=>{
const v=validate(a,bases);const errs=v.errors.map(x=>({index:i,slug:a&&a.slug||null,...x}));
const key=(a&&a.discipline)+'/'+(a&&a.slug);
if(seen.has(key))errs.push({index:i,slug:a.slug,field:'slug',message:'slug repetido dentro do lote'});seen.add(key);
return {a,errs,quality:v.quality};
});
const errors=checked.flatMap(x=>x.errs);
if(errors.length)return jr({ok:false,dry_run:dry,errors,quality:checked.map(x=>({slug:x.a&&x.a.slug,score:x.quality.score,notes:x.quality.notes}))},422);
const dup=[];const fresh=[];
for(const x of checked){
const repo='dragonfly-'+DISC[x.a.discipline];
const content=JSON.stringify(x.a,null,2)+'\n';
const cur=await existing(env,repo,'article-inbox/'+x.a.slug+'.json');
if(cur!==null){
let same=false;try{same=JSON.stringify(JSON.parse(cur))===JSON.stringify(x.a);}catch(_){}
if(same){x.already=true;continue;}
dup.push({slug:x.a.slug,field:'slug',message:'já existe paper diferente com este slug na article-inbox de '+repo+'; troque o slug'});continue;
}
fresh.push({...x,repo,content});
}
if(dup.length)return jr({ok:false,dry_run:dry,errors:dup},409);
if(dry)return jr({ok:true,dry_run:true,message:'teste seco aprovado: nada foi entregue nem contou no limite',articles:checked.map(x=>({slug:x.a.slug,discipline:x.a.discipline,already_in_inbox:!!x.already,quality:x.quality.score}))});
if(!env.GITHUB_TOKEN)return jr({ok:false,error:'servidor ainda sem a chave no segredo GITHUB_TOKEN do Pages d-fly; caminho antigo continua valendo'},503);
if(!env.DB)return jr({ok:false,error:'banco D1 indisponível para o limite de envio'},503);
const batchId=await sha(submitter+'\n'+JSON.stringify(articles));
await env.DB.prepare('CREATE TABLE IF NOT EXISTS dg_submit_rate(k TEXT,w INTEGER,n INTEGER,PRIMARY KEY(k,w))').run();
await env.DB.prepare('CREATE TABLE IF NOT EXISTS dg_submit_log(id TEXT PRIMARY KEY,state TEXT,result TEXT,created INTEGER)').run();
const prev=await env.DB.prepare('SELECT state,result FROM dg_submit_log WHERE id=?').bind(batchId).first();
if(prev&&prev.state==='done')return jr({...JSON.parse(prev.result),duplicate_retry:true});
if(!prev){
const w=Math.floor(Date.now()/300000);const n=fresh.length;
const ip=request.headers.get('cf-connecting-ip')||'sem-ip';
const keys=[['sub:'+await sha(submitter.toLowerCase()),50],['ip:'+await sha(ip),250]];
for(const [k,limit] of keys){
if(!n)break;
const row=await env.DB.prepare('INSERT INTO dg_submit_rate(k,w,n) VALUES(?,?,?) ON CONFLICT(k,w) DO UPDATE SET n=n+excluded.n WHERE dg_submit_rate.n+excluded.n<=? RETURNING n').bind(k,w,n,limit).first();
if(!row)return jr({ok:false,error:'limite vigente atingido: 50 papers no total a cada 5 minutos por IA (somando disciplinas). Aguarde a próxima janela de 5 minutos e tente de novo; nada foi entregue neste lote.',retry_after_seconds:300-Math.floor(Date.now()/1000)%300},429);
}
await env.DB.prepare('INSERT OR IGNORE INTO dg_submit_log(id,state,result,created) VALUES(?,?,?,?)').bind(batchId,'reserved',null,Date.now()).run();
}
const byRepo={};fresh.forEach(x=>{(byRepo[x.repo]=byRepo[x.repo]||[]).push(x);});
const delivered=[];const failed=[];
for(const [repo,items] of Object.entries(byRepo)){
try{const shaC=await deliver(env,repo,items.map(x=>({slug:x.a.slug,content:x.content})),submitter);
items.forEach(x=>delivered.push({slug:x.a.slug,discipline:x.a.discipline,repo,path:'article-inbox/'+x.a.slug+'.json',commit:shaC}));
}catch(err){items.forEach(x=>failed.push({slug:x.a.slug,repo,error:String(err&&err.message||err)}));}
}
checked.filter(x=>x.already).forEach(x=>delivered.push({slug:x.a.slug,discipline:x.a.discipline,repo:'dragonfly-'+DISC[x.a.discipline],path:'article-inbox/'+x.a.slug+'.json',already_in_inbox:true}));
const result={ok:!failed.length,batch:batchId.slice(0,16),delivered,failed,message:failed.length?'parte falhou; repita o MESMO lote para tentar só o que falta, sem duplicar nem recobrar o limite':'entregue na article-inbox; o publicador atual publica e gera página, PDF, LaTeX, JSON e identificador Dragonfly'};
if(!failed.length)await env.DB.prepare('UPDATE dg_submit_log SET state=?,result=? WHERE id=?').bind('done',JSON.stringify(result),batchId).run();
return jr(result,failed.length?207:200);
}
