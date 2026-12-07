exec(open('v12.py').read())
exec(open('build.py').read().split('T=[')[0])
exec(open('texts.py').read())
import re,unicodedata
PN=['Clássica','Medieval','Moderna','Contemporânea']; PC=['#2A201A','#5B3A24','#8E2A1E','#C9A24B']
def slug(t): return re.sub(r'[^a-z0-9]+','-',unicodedata.normalize('NFKD',t.lower()).encode('ascii','ignore').decode()).strip('-')
S=[x['slug'] for x in EX]
def ph(i,cls=''): return img(i%8,cls,cap=False)
def pe(k,cls='',off=0):
    x=EX[k]
    if x['fp'] and not off:
        src=x['fp'] if x['fp'].startswith('http') else x['fp'].lstrip('/')
        return f'<figure class="ph {cls}"><img src="{src}" alt="{_h.escape(x["t"])}" loading="lazy"></figure>'
    return img((x['foto']+off)%8,cls,cap=False)
def L(*ix): return [RECENT[i%N] for i in ix]
def link(k): return f'ensaio.html#{S[k]}'
def card(k,cls='mc'):
    e=E[k]; return f'<a class="{cls}" data-p="{e[0]}" href="{link(k)}">{pe(k,"v"+str(k%4))}<h3>{e[1]}</h3><small>{PN[e[0]]} · {e[6]} min</small></a>'
def row(k): return f'<a class="row" href="{link(k)}">{pe(k)}<h2>{E[k][1]}</h2></a>'
def marq(t): return f'<div class="mq" aria-label="{t}"><div>'+f'<span>{t}</span>'*4+'</div></div>'
def news(i): return f'<form class="nl demo"><span>Assine nossa newsletter</span><input placeholder="Nome" aria-label="Nome"><input type="email" required placeholder="E-mail" aria-label="E-mail"><button>Enviar</button></form>'
css='''<style>
.mc{display:block}.mc .ph{height:300px;margin-bottom:10px}.mc .v1{height:460px}.mc .v2{height:380px}.mc .v3{height:230px}.mc h3{font-weight:400;font-size:clamp(20px,2vw,29px);line-height:1.05;text-align:justify;margin-bottom:6px}.mc .ph img,.row .ph img{transition:scale .7s}.mc:hover .ph img,.row:hover .ph img{scale:1.05}.mc:hover,.row:hover{opacity:1}
.mas{columns:4;column-gap:20px;padding:20px}.mas .mc{break-inside:avoid;margin-bottom:56px}.mas .mc[hidden]{display:none}
.nl{display:grid;grid-template-columns:1fr 1fr 1fr 1fr;gap:20px;border-block:1px solid var(--l);padding:18px 20px;align-items:center}.nl input{background:none;border:0;font:inherit;color:inherit;min-width:0;width:100%}.nl button{background:none;border:0;font:inherit;color:inherit;text-align:left;cursor:pointer}
.band{background:var(--b,#5B3A24);color:var(--c,#F1E6CC)}.huge{font-family:Anton,Impact,sans-serif;text-transform:uppercase;font-weight:400;font-size:17vw;line-height:1.25;white-space:nowrap;transform:skewX(-12deg);overflow:visible;text-align:center}.clip{overflow:hidden}
.row{display:grid;grid-template-columns:1fr 1fr;gap:20px;padding:20px;border-top:1px solid rgba(201,162,75,.35)}.row .ph{height:min(600px,70vw)}.row h2,.title{font-weight:400;font-size:clamp(34px,5.6vw,82px);line-height:1;text-align:justify;letter-spacing:-.01em}
.about{padding:60px 20px;display:grid;grid-template-columns:1fr 1fr;gap:20px}.about .ph{height:420px}.about p{grid-column:2;font-size:clamp(22px,2.4vw,35px);line-height:1.08}
.cuts{display:grid;grid-template-columns:2fr repeat(4,1fr);gap:20px;padding:20px;align-items:start}.cuts .ph{height:150px}.cuts .ph:first-child{height:640px}.cuts .ph:nth-child(4){height:230px}.cuts img{mix-blend-mode:multiply}
.cta{background:#C9A24B!important;color:#0B0807!important;padding:30px 0 0!important}.cta .giant{font-size:22vw!important;line-height:1.3}.tn{background:#C9A24B;color:#0B0807}
.mq{overflow:hidden;white-space:nowrap}.mq div{display:inline-block;animation:run 28s linear infinite}.mq span{display:inline-block;font-family:Anton,Impact,sans-serif;text-transform:uppercase;font-size:25vw;line-height:1.3;transform:skewX(-12deg);padding-right:5vw}@keyframes run{to{transform:translateX(-50%)}}
.duo{display:flex;justify-content:space-between;gap:20px;padding:10px 20px 20px;font-size:clamp(28px,4.6vw,66px)}.wide{padding:0 20px}.wide .ph{height:80vh}
.filters{display:grid;grid-template-columns:2fr 1fr 1fr;gap:20px;padding:40px 20px 0}.filters button{background:none;border:0;font:inherit;color:inherit;opacity:.45;cursor:pointer;margin-right:10px}.filters button[aria-pressed=true]{opacity:1}.filters input{background:none;border:0;border-bottom:1px solid var(--l);font:inherit;color:inherit;min-width:0}
table{width:calc(100% - 40px);margin:0 20px 60px;border-collapse:collapse}th,td{text-align:left;padding:14px 8px 14px 0;border-bottom:1px solid var(--l);font-weight:400}tbody tr:hover{background:#2A201A}td a{display:block}
.cols{display:grid;grid-template-columns:1fr 3fr;gap:20px;padding:50px 20px;border-top:1px solid var(--l)}.four{display:grid;grid-template-columns:repeat(4,1fr);gap:20px}.four .ph{height:360px;margin-bottom:10px}
.bars{width:130px;height:44px;margin:0 20px 20px auto;background:repeating-linear-gradient(90deg,#F1E6CC 0 2px,transparent 2px 4px,#F1E6CC 4px 8px,transparent 8px 10px,#F1E6CC 10px 11px,transparent 11px 15px)}
.cf{display:grid;gap:14px}.cf input,.cf textarea{background:none;border:0;border-bottom:1px solid var(--l);font:inherit;color:inherit;padding:10px 0}.cf button{justify-self:start;background:none;border:0;font:inherit;color:inherit;cursor:pointer}
.top{display:grid;grid-template-columns:1fr 3fr;gap:20px;padding:40px 20px 20px;align-items:end}.meta2 b{display:inline-block;background:#F1E6CC;color:#0B0807;font-size:11px;text-transform:uppercase;padding:2px 5px;margin:0 4px 8px 0}.meta2 p{opacity:.75}
.body{display:grid;grid-template-columns:1fr 3fr;gap:20px;padding:0 20px}.side{position:sticky;top:140px;align-self:start;display:grid;grid-template-columns:1fr 1fr;gap:12px}.side .ph{height:100px;opacity:.35;transition:opacity .3s}.side a:hover .ph{opacity:1}.main>.ph{height:90vh}.three{display:grid;grid-template-columns:1.4fr 1fr 1fr;gap:20px;padding:50px 0}.three blockquote{font-size:clamp(24px,2.8vw,40px);line-height:1.08;text-align:justify}
.pg{display:flex;justify-content:space-between;gap:20px;padding:30px 20px}.intro{padding:80px 20px;font-size:clamp(24px,3.3vw,48px);line-height:1.1}.ihead{padding:40px 20px 0}
.since{overflow:hidden;white-space:nowrap;border-block:1px solid var(--l);padding:14px 0}.since div{display:inline-block;animation:run 24s linear infinite;font-family:Anton,Impact,sans-serif;text-transform:uppercase;font-size:44px}
@media(max-width:760px){.mas{columns:2}.mc .ph{height:190px}.mc .v1{height:280px}.nl,.row,.about,.top,.body,.three,.cols,.filters{grid-template-columns:1fr}.about p{grid-column:1}.cuts{grid-template-columns:repeat(4,1fr)}.cuts .ph:first-child{grid-column:1/-1;height:340px}.cuts .ph{height:80px!important}.cuts .ph:first-child{height:340px!important}.row .ph{height:340px}.four{grid-template-columns:1fr 1fr}.four .ph{height:220px}.side{position:static;grid-template-columns:repeat(4,1fr)}.main>.ph{height:60vh}.wide .ph{height:55vh}th:nth-child(2),td:nth-child(2){display:none}}
@media(prefers-reduced-motion:reduce){.mq div{animation:none}}
.sp{cursor:pointer}[hidden]{display:none!important}
footer>div{grid-column:auto!important}footer>*{min-width:0}footer input{width:0;background:none}footer input::placeholder{color:#F1E6CC}footer .logo{display:block}footer{background:#0B0807;border-top:1px solid var(--l)}
</style></head>'''
demo=r"""<script>(function(){var KEY="92023208-b4b0-4dab-ba6f-c4bb999794d6";
document.querySelectorAll("form.demo,form#news").forEach(function(f){
var b=f.querySelector("button"),old=b.textContent,nl=f.classList.contains("nl")||f.id==="news";
f.addEventListener("submit",function(e){e.preventDefault();
var p={access_key:KEY,from_name:"Site Ser Política",subject:nl?"Nova inscrição na newsletter · Ser Política":"Nova mensagem pelo site · Ser Política"};
f.querySelectorAll("input,textarea").forEach(function(x){if(x.type==="email")p.email=x.value;else if(x.tagName==="TEXTAREA")p.message=x.value;else p.name=x.value});
if(nl)p.message="Pedido de inscrição na newsletter.";
b.disabled=true;b.textContent="Enviando…";
fetch("https://api.web3forms.com/submit",{method:"POST",headers:{"Content-Type":"application/json",Accept:"application/json"},body:JSON.stringify(p)}).then(function(r){return r.json()}).then(function(j){if(!j.success)throw 0;f.reset();b.textContent=nl?"Inscrição enviada. Obrigada!":"Mensagem enviada. Obrigada!"}).catch(function(){b.textContent="Não enviou. Tente de novo."}).then(function(){setTimeout(function(){b.disabled=false;b.textContent=old},4500)})})})})();</script>"""
def navfix(h):
    h=re.sub(r'<header>.*?</header>',lambda m:header,h,1,re.S)
    h=re.sub(r'(<footer.*?)<nav>.*?</nav>',r'\1<nav><a href="revista.html">Revista</a><br><a href="edicoes.html">Edições</a><br><a href="arquivo.html">Arquivo</a><br><a href="sobre.html">Sobre</a></nav>',h,1,re.S)
    h=h.replace('<footer','<div class="since" aria-hidden="true"><div>'+'Desde 2026 · Ser Política · '*12+'</div></div><footer',1) if 'class="since"' not in h else h
    return h.replace('</head>',css,1).replace('</body>',demo+'</body>')
home=open('../public/ser-politica.html').read()
li=lambda a:''.join(f"<li class='n'><a href='{u}'>{t}</a></li>" for t,u in a)
logo=re.search(r'<a class="logo".*?</a>',home).group(0)
header=(f'<header>{logo}<nav><a href="edicoes.html"><strong>Edições</strong></a><ul>{li([(n,f"edicao.html#{i}") for i,n in enumerate(PN)])}</ul></nav>'
 f'<nav><a href="revista.html"><strong>Revista</strong></a><ul>{li([(n,f"revista.html#{i}") for i,n in enumerate(PN)])}</ul></nav>'
 '<div class="right"><a href="arquivo.html">[Arquivo]</a><button id="menu" aria-expanded="false">[Menu]</button><nav><a href="sobre.html">[Sobre]</a> <a href="#carta">[Assinar]</a></nav></div></header>')
# home
wrap=re.search(r'<div class="wrap.*?</h1>.*?</div>',home,re.S).group(0)
hero=''.join(f'<a class="card" href="{link(k)}" style="--h:{h}px"><span>{E[k][1]}</span>{pe(k)}</a>' for k,h in zip(L(0,1,2,3,4,5,6,7),[200,330,410,360,230,240,380,270]))
feed=''.join(f'<a class="item" href="{link(k)}">{pe(k)}<div><small>{PN[E[k][0]]} · {E[k][6]} min</small><h3>{E[k][1]}</h3><small class="g">{EX[k]["au"]}</small></div></a>' for k in L(0,1,2,3,4))
col=lambda ks:'<div class="col">'+''.join(f'<a href="{link(k)}">{pe(k)}<p>{E[k][1]}</p></a>' for k in ks)+'</div>'
spines=''.join(f'<button class="sp{" on" if i==0 else ""}" data-href="edicao.html#{i}" style="--c:{c};{"color:#0B0807" if i==3 else ""}" aria-expanded="{str(i==0).lower()}"><b>Nº0{i+1}</b><span class="t">{PN[i]}</span><span class="d">{" · ".join(e[1] for e in E if e[0]==i)}<br>[Abrir edição]</span></button>' for i,c in enumerate(PC))
main=(f'<main><div class="strip hero">{hero}</div>{wrap}<section class="feed" id="novidades"><div class="bar"><span>O que há de novo</span><a href="arquivo.html">Explorar tudo</a></div><div class="strip">{feed}</div></section>'
 f'<section class="mas">{"".join(card(k) for k in L(0,1,2,3,4,5,6,7))}</section>{news(0)}'
 f'<section class="band" id="ensaio"><div class="clip"><div class="huge" data-move="0.25">A edição</div></div>{row(L(0)[0])}{row(L(1)[0])}</section>'
 f'<section class="issue"><div class="word">Edição</div>{col(L(0,1,2))}{col(L(3,4,5))}<div class="word r">Nº04</div></section>'
 f'<section class="about band" style="--b:#2A201A">{ph(5)}{ph(7)}<p>SER POLÍTICA é uma revista de filosofia política organizada em edições. Cada edição atravessa um período e volta dele com perguntas para agora: quem manda, por que obedecemos, o que é comum, o que pode uma multidão. Lemos os clássicos sem reverência e a rua sem pressa. Pensar, aqui, é um modo de tomar parte.</p></section>'
 f'<div class="pin"><div class="stick"><section class="spines" id="leituras" aria-label="Edições">{spines}</section></div></div>'
 f'<section class="cta"><div class="giant">Cortes da rua · Cortes da rua · Cortes da rua</div><div class="cuts">{ph(6)}{ph(2)}{ph(4)}{ph(1)}{ph(3)}</div></section>'
 f'<section>{row(L(2)[0])}{row(L(3)[0])}{row(L(4)[0])}</section></main>')
home=re.sub(r'<main>.*</main>',lambda m:main,home,1,re.S)
home=navfix(home).replace('</body>',"<script>document.querySelectorAll('.sp').forEach(b=>b.addEventListener('click',()=>location.href=b.dataset.href))</script></body>")
open('../public/ser-politica.html','w').write(home)
foot=re.search(r'<footer.*?</footer>',home,re.S).group(0)
ed=navfix(re.sub(r'<footer.*?</footer>',lambda m:foot,open('../public/edicoes.html').read(),flags=re.S))
ed=ed.replace('</body>',"<script>document.querySelectorAll('.panel').forEach(p=>{const a=document.createElement('a');a.href='edicao.html#'+p.id.slice(1);a.textContent='[Abrir edição]';p.append(a)})</script></body>")
open('../public/edicoes.html','w').write(ed)
shell=open('../public/edicoes.html').read(); shell=shell[:shell.index('<main>')],shell[shell.index('</main>')+7:]
tail=re.sub(r'<script>.*?</script>','',shell[1],flags=re.S)
base="<script>const $=s=>document.querySelector(s),$$=s=>[...document.querySelectorAll(s)];$('#menu').onclick=e=>e.target.setAttribute('aria-expanded',$('header').classList.toggle('open'));"
def page(f,title,body,js=''):
    h=re.sub(r'<title>.*?</title>',f'<title>{title} · Ser Política</title>',shell[0])+'<main>'+body+'</main>'+tail.replace('</body>',base+js+'</script>'+demo+'</body>')
    open(f'../public/{f}.html','w').write(h)
btn=''.join(f'<button data-f="{i}" aria-pressed="false">{n}</button>' for i,n in enumerate(PN))
page('revista','Revista',f'<div class="filters"><div><button data-f="" aria-pressed="true">Todos</button>{btn}</div><input id="q" placeholder="Pesquisar..." aria-label="Pesquisar"><span class="g" id="n">{N} ensaios</span></div><section class="mas">{"".join(card(k) for k in range(N))}</section>{news(1)}',
 "let f='';const norm=t=>t.toLowerCase().normalize('NFD').replace(/[\\u0300-\\u036f]/g,'');function go(){let n=0;$$('.mc').forEach(c=>{c.hidden=!((f===''||c.dataset.p===f)&&norm(c.textContent).includes(norm($('#q').value)));n+=!c.hidden});$('#n').textContent=n+(n===1?' ensaio':' ensaios');$$('[data-f]').forEach(b=>b.setAttribute('aria-pressed',b.dataset.f===f))}$$('[data-f]').forEach(b=>b.onclick=()=>{f=b.dataset.f;go()});$('#q').oninput=go;onhashchange=()=>{f=location.hash.slice(1);go()};onhashchange();")
rows=''.join(f'<tr><td><a href="{link(k)}">{e[1]}</a></td><td>{EX[k]['data'][:4]}</td><td><a href="edicao.html#{e[0]}">Nº0{e[0]+1}: {PN[e[0]]}</a></td></tr>' for k,e in enumerate(E))
page('arquivo','Arquivo',f'{marq("Arquivo ·")}<table><thead><tr><th>Título</th><th>Ano</th><th>Edição</th></tr></thead><tbody>{rows}</tbody></table>')
desks=''.join(f'<a href="edicao.html#{i}">{ph(i+2)}<strong>Mesa {PN[i]}</strong><br><span class="g">{d}</span></a>' for i,d in enumerate(["Gregos e romanos","Fé, razão e lei","Estado e liberdade","Poder, trabalho e desejo"]))
page('sobre','Sobre',f'{marq("Ser Política ·")}<div class="duo"><span>Revista Ser Política</span><span>Sobre nós</span></div><div class="bars" aria-hidden="true"></div><div class="wide">{ph(0)}</div>'
 f'<section class="about">{ph(4)}<div><p style="font-size:inherit">SER POLÍTICA é uma revista de filosofia política em edições, feita a partir de São Paulo. O nome diz o programa: ser já é tomar parte, e o S e o P guardam a cidade de onde falamos.</p><br><p>Habitamos o intervalo entre o livro e o muro. Entre o conceito demorado e a frase escrita às pressas. Interessa-nos o momento em que uma ideia deixa de ser assunto de especialista e passa a disputar a vida.</p><br><p>Esta não é uma filosofia para consolar. Ela pergunta quem desenhou as regras, a quem servem e o que muitos juntos podem fazer com elas. Cada edição atravessa um período. Cada ensaio defende uma pergunta.</p></div></section>'
 f'<section class="cols"><span>Mesas editoriais</span><div class="four">{desks}</div></section><section class="cols"><span>Contato</span><form class="cf demo"><input placeholder="Nome" aria-label="Nome"><input type="email" required placeholder="E-mail" aria-label="E-mail"><textarea rows="3" placeholder="Mensagem" aria-label="Mensagem"></textarea><button>[Enviar]</button></form></section>'
 '<section class="cols"><span>Colofão</span><p>Publicado em 2026, versão 1.0. Composta em Anton e Archivo. Escrita desde São Paulo.</p></section>')
arts=''
for k,e in enumerate(E):
    p,t,d,a,b,q,m=e; side=''.join(f'<a href="{link(j)}" aria-label="{E[j][1]}">{pe(j)}</a>' for j in [(k+i)%N for i in range(1,5)])
    x=EX[k]; rest=''.join(x['bl'][2:]); ano=x['data'][:4]
    q2=f'<blockquote>{q}</blockquote>' if q else ''
    blk2=f'<div class="three">{q2}<div>{rest}</div></div>' if (q or rest) else ''
    arts+=(f'<article2 id="{S[k]}" hidden><div class="top"><div class="meta2"><b>{PN[p]}</b><b>Ensaio</b><p>Escrito por: {_h.escape(x["au"])}<br>Parte da edição: Nº0{p+1}<br>Publicado: {ano}<br>Tempo de leitura: {m} min</p></div><h1 class="title">{t}</h1></div>'
     f'<div class="body"><aside class="side">{side}</aside><div class="main">{pe(k)}<div class="three"><blockquote>{d}</blockquote>{a}{b}</div>{pe(k,off=3)}{blk2}</div></div>'
     f'<nav class="pg"><a href="{link((k-1)%N)}">← {E[(k-1)%N][1]}</a><a href="{link((k+1)%N)}">{E[(k+1)%N][1]} →</a></nav></article2>')
router=lambda sel,first:f"function r(){{let t=document.getElementById(location.hash.slice(1));if(!t||!t.matches('{sel}'))t=$('{sel}');$$('{sel}').forEach(a=>a.hidden=a!==t);scrollTo({{top:0,behavior:'instant'}})}}onhashchange=r;r();"
page('ensaio','Ensaio',arts.replace('<article2','<div class="art"').replace('</article2>','</div>'),router('.art',0))
iss=''
for i,n in enumerate(PN):
    ks=[k for k,e in enumerate(E) if e[0]==i]; col_='#0B0807' if i==3 else '#F1E6CC'
    iss+=(f'<div class="iss" id="{i}" hidden><div class="band" style="--b:{PC[i]};--c:{col_}"><h1 class="title ihead">{n}</h1><div class="wide">{ph(i*2+1)}</div><div class="duo"><span>Edição</span><span>Nº0{i+1}</span></div></div><p class="intro">{ISS[i]}</p>{"".join(row(k) for k in ks)}</div>')
page('edicao','Edição',iss,router('.iss',0))
