from urllib.parse import quote
def u(n,w=1200,h="commons.wikimedia.org"): return f"https://{h}/wiki/Special:FilePath/{quote(n)}?width={w}"
B="1968-05 Évènements de mai à Bordeaux - "
P=[(u(B+"Cours Victor-Hugo.jpg"),"Bordeaux, Cours Victor-Hugo","Tangopaso, domínio público"),
(u(B+"Rue des Ayres.jpg"),"Bordeaux, Rue des Ayres","Tangopaso, domínio público"),
(u(B+"Rue Paul-Bert 1.jpg"),"Bordeaux, Rue Paul-Bert","Tangopaso, domínio público"),
(u(B+"Rue Paul-Bert 2.jpg"),"Bordeaux, Rue Paul-Bert","Tangopaso, domínio público"),
(u(B+"Rue Sainte-Catherine.jpg"),"Bordeaux, Rue Sainte-Catherine","Tangopaso, domínio público"),
(u("11-12.06.68 Mai 68. Nuit d'émeutes. Manif. Barricades.Dégâts (1968) - 53Fi1037.jpg"),"Toulouse, junho de 1968","André Cros, Arquivos de Toulouse, CC BY-SA 4.0"),
(u("Graffito in University of Lyon classroom during student revolt of 1968.jpg",1200,"en.wikipedia.org"),"Inscrição numa sala da Universidade de Lyon","George Garrigues, CC BY-SA 3.0"),
(u("University of Lyon Law School with graffiti June 1968.jpg",1200,"en.wikipedia.org"),"Faculdade de Direito de Lyon, junho de 1968","George Garrigues, CC BY-SA 3.0")]
def img(i,cls="",cap=True):
    s,a,c=P[i]; pg=s.split('?')[0].replace('Special:FilePath/','File:'); k=f'<figcaption><a href="{pg}" target="_blank" rel="noopener">{a} · {c}</a></figcaption>' if cap else ''
    return f'<figure class="ph {cls}"><img src="{s.replace(chr(39),"%27")}" alt="{a}" loading="lazy" onerror="this.remove()">{k}</figure>'
T=["O desejo também faz política","A rua como texto","Quem tem medo da imaginação?","Obedecer: por que consentimos?","O comum não é de ninguém","Palavra pichada, palavra viva","Democracia é conflito","A potência da multidão"]
hero="".join(f'<a class="card" href="#ensaio" style="--h:{h}px"><span>{T[i]}</span>{img(i,cap=False)}</a>' for i,h in enumerate([200,330,410,360,230,240,380,270]))
temas=["Poder","Desejo","Liberdade","Comum","Revolta"]
news="".join(f'<a class="item" href="#ensaio">{img(i,cap=False)}<div><small>{temas[i%5]} · {m} min</small><h3>{T[i]}</h3><small class="g">Sarah Rosa</small></div></a>' for i,m in zip(range(1,8),[6,4,9,7,5,11,8]))
cols=[("#7AA17B","Poder","Como o poder se exerce nos gestos pequenos, nas rotinas e naquilo que aceitamos sem perguntar."),("#828282","Desejo","O desejo como força que produz mundos, e não apenas como falta de alguma coisa."),("#7A7BA1","Liberdade","Ser livre é compreender o que nos determina e ampliar, com outros, o que podemos fazer."),("#9C7A89","Comum","Aquilo que só existe quando é partilhado: a língua, a cidade, o cuidado."),("#A0897A","Revolta","O instante em que o que parecia natural passa a ser intolerável.")]
spines="".join(f'<button class="sp{" on" if i==0 else ""}" style="--c:{c}" aria-expanded="{str(i==0).lower()}"><b>Nº0{i+1}</b><span class="t">{n}</span><span class="d">{d}</span></button>' for i,(c,n,d) in enumerate(cols))
serv="".join(f'<li><b>0{i+1}</b><h3>{a}</h3><p>{b}</p></li>' for i,(a,b) in enumerate([("Ensaios","Textos autorais sobre filosofia e vida pública."),("Leituras","Percursos por livros, um capítulo de cada vez."),("Glossário","Conceitos explicados sem pressa e sem jargão."),("Cartas","Uma newsletter para pensar entre uma urgência e outra.")]))
css="""
:root{--k:#000;--w:#fff;--g:#828282;--l:#BFBFBF;--m:20px}
*{box-sizing:border-box;margin:0;padding:0}html{scroll-behavior:smooth}
body{font-family:Archivo,Arial,sans-serif;background:var(--w);color:var(--k);overflow-x:hidden;line-height:1.35}
a{color:inherit;text-decoration:none}a:hover{opacity:.6}
.giant,.logo,.sp .t{font-family:Anton,Impact,sans-serif;text-transform:uppercase;font-weight:400}
header{display:grid;grid-template-columns:2fr 2fr 2fr auto;gap:var(--m);padding:var(--m)}
.logo{font-size:24px;transform:skewX(-12deg);justify-self:start}
header ul{list-style:none;color:var(--g)}header strong{font-weight:500}
.right{display:flex;gap:16px;align-items:start}#menu{display:none;background:none;border:0;font:inherit}
.strip{display:flex;gap:var(--m);overflow-x:auto;scrollbar-width:none;padding:0 var(--m);cursor:grab}
.hero{align-items:flex-end;min-height:520px;padding-top:30px}
.card{flex:0 0 220px}.card span{display:block;color:var(--g);margin-bottom:12px}.card .ph{height:var(--h)}
.ph{position:relative;background:var(--l);overflow:hidden}
.ph img{width:100%;height:100%;object-fit:cover;display:block;filter:grayscale(1) contrast(1.1)}
figcaption{position:absolute;left:0;bottom:0;background:#fff;font-size:10px;padding:3px 5px;max-width:100%}
.card figcaption,.item figcaption{display:none}
.giant{white-space:nowrap;line-height:1.05;transform:skewX(-12deg);display:inline-block}
.wrap{overflow:hidden;padding-top:16px}#brand{font-size:19.5vw;padding-left:3vw}
.search{display:grid;grid-template-columns:2fr 1fr 1fr 1fr;border-block:1px solid;margin:40px var(--m)}
.search>*{border:0;border-right:1px solid var(--l);background:none;font:inherit;padding:18px 10px;border-radius:0;min-width:0}
.bar{display:flex;justify-content:space-between;padding:16px var(--m)}.g{color:var(--g)}
.feed{border-block:1px solid var(--l)}
.item{flex:0 0 420px;display:flex;gap:16px;padding:20px 0}.item .ph{width:120px;height:150px;flex:none}.item h3{font-size:22px;font-weight:400;margin:8px 0 14px}small{text-transform:uppercase;font-size:12px}
.feature{background:var(--g);display:grid;grid-template-columns:1fr 1fr;gap:var(--m);padding:var(--m);margin:80px 0}
.feature .ph{height:640px}.feature h2{font-size:clamp(38px,5.5vw,82px);font-weight:400;line-height:1;text-align:justify}
article{max-width:760px;margin:0 auto;padding:0 var(--m);font-size:20px}article p{margin-bottom:1.1em}article h2{font-weight:400;font-size:44px;line-height:1.05;margin-bottom:30px}
.spines{display:flex;gap:8px;height:480px;margin:100px var(--m)}
.sp{flex:0 0 52px;background:var(--c);border:0;position:relative;overflow:hidden;cursor:pointer;font:inherit;text-align:left;transition:flex-basis .5s,flex-grow .5s}
.sp b{position:absolute;bottom:14px;left:12px;font-size:13px}.sp .t{position:absolute;top:14px;left:10px;writing-mode:vertical-rl;font-size:30px}
.sp .d{position:absolute;left:80px;bottom:14px;width:min(420px,60%);font-size:26px;opacity:0;transition:opacity .4s}
.sp.on{flex:1 1 52px}.sp.on .d{opacity:1}
ol{list-style:none;margin:0 var(--m);border-top:1px solid}li{display:grid;grid-template-columns:1fr 2fr 2fr;gap:var(--m);padding:26px 0;border-bottom:1px solid}li h3{font-size:36px;font-weight:400}
.gal{display:grid;grid-template-columns:2fr 1fr 1fr;grid-auto-rows:300px;gap:var(--m);padding:100px var(--m)}.gal .ph:first-child{grid-row:span 2}.gal .ph:nth-child(4){grid-column:span 2}
.cta{background:#A0897A;overflow:hidden;padding:40px 0;text-align:center}.cta .giant{font-size:34vw}.cta p{font-size:28px}
footer{padding:60px var(--m) 24px;display:grid;grid-template-columns:2fr 2fr 1fr;gap:40px}footer form{display:flex;border-bottom:1px solid;margin-top:16px}footer input{flex:1;min-width:0;border:0;font:inherit;padding:10px 0}footer button{border:0;background:none;font:inherit;cursor:pointer}footer .legal{grid-column:1/-1;border-top:1px solid var(--l);padding-top:16px;font-size:12px}
.rv{opacity:0;transform:translateY(30px);transition:.8s}.rv.in{opacity:1;transform:none}
@media(max-width:760px){header{grid-template-columns:1fr auto}header nav{display:none}header.open nav{display:block;grid-column:1/-1}#menu{display:block}
.search,.feature,footer,li{grid-template-columns:1fr}.search>*{border-right:0;border-bottom:1px solid var(--l)}.item{flex-basis:86vw}.feature .ph{height:420px}
.spines{flex-direction:column;height:620px}.sp .t{writing-mode:horizontal-tb;left:70px;top:10px;font-size:24px}.sp b{top:18px;bottom:auto}.sp .d{left:14px;width:90%;font-size:18px}
.gal{grid-template-columns:1fr}.gal .ph{grid-area:auto!important}}
@media(prefers-reduced-motion:reduce){html{scroll-behavior:auto}*{transition:none!important}.rv{opacity:1;transform:none}}
"""
js="""
const $=s=>document.querySelector(s),$$=s=>[...document.querySelectorAll(s)],calm=matchMedia('(prefers-reduced-motion:reduce)').matches;
$('#menu').onclick=e=>e.target.setAttribute('aria-expanded',$('header').classList.toggle('open'));
$$('.strip').forEach(s=>{let x,l,moved;s.onpointerdown=e=>{if(e.pointerType==='mouse'){x=e.clientX;l=s.scrollLeft;moved=false;e.preventDefault()}};addEventListener('pointermove',e=>{if(x!=null){s.scrollLeft=l-(e.clientX-x);if(Math.abs(e.clientX-x)>5)moved=true}});addEventListener('pointerup',()=>x=null);s.addEventListener('click',e=>{if(moved){e.preventDefault();moved=false}},true);
let hold=false,p=0;['pointerenter','touchstart','focusin'].forEach(n=>s.addEventListener(n,()=>hold=true));['pointerleave','touchend','focusout'].forEach(n=>s.addEventListener(n,()=>hold=false));
if(!calm)setInterval(()=>{if(hold){p=s.scrollLeft;return}p+=.6;if(p>=s.scrollWidth-s.clientWidth)p=0;s.scrollLeft=p},30)});
$$('.sp').forEach(b=>{const o=()=>$$('.sp').forEach(n=>{n.classList.toggle('on',n===b);n.setAttribute('aria-expanded',n===b)});b.onclick=b.onmouseenter=b.onfocus=o});
if(!calm){addEventListener('scroll',()=>$$('[data-move]').forEach(e=>e.style.translate=(e.getBoundingClientRect().top-innerHeight/2)*+e.dataset.move+'px'),{passive:true});
const io=new IntersectionObserver(a=>a.forEach(e=>e.isIntersecting&&e.target.classList.add('in')),{threshold:.1});$$('.feature .ph,.gal .ph').forEach(e=>{e.classList.add('rv');io.observe(e)})}
const norm=t=>t.toLowerCase();function find(){const q=norm($('#q').value),t=$('#tema').value,m=+$('#tempo').value;let n=0;$$('.item').forEach(i=>{const s=i.querySelector('small').textContent,ok=norm(i.querySelector('h3').textContent).includes(q)&&(!t||s.startsWith(t))&&(!m||parseInt(s.split('·')[1])<=m);i.style.display=ok?'':'none';n+=ok});$('#n').textContent=n+(n===1?' ensaio':' ensaios')}
$$('.search input,.search select').forEach(e=>e.oninput=find);
$('#news').onsubmit=e=>{e.preventDefault();$('#msg').textContent='Demonstração: o envio ainda não está conectado.'};
"""
opt="".join(f"<option>{t}</option>" for t in temas)
html=f"""<!DOCTYPE html><html lang="pt-BR"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Sarah Rosa · Filosofia política</title>
<link href="https://fonts.googleapis.com/css2?family=Anton&family=Archivo:wght@400;500;700&display=swap" rel="stylesheet"><style>{css}</style></head><body>
<header><a class="logo" href="#">Sarah Rosa</a><nav><a href="#novidades"><strong>Ensaios</strong></a><ul><li_>Poder</li_><li_>Desejo</li_><li_>Liberdade</li_></ul></nav><nav><a href="#leituras"><strong>Leituras</strong></a><ul><li_>Temas</li_><li_>Glossário</li_><li_>Cartas</li_></ul></nav><div class="right"><button id="menu" aria-expanded="false">[Menu]</button><nav><a href="#ensaio">[Sobre]</a> <a href="#carta">[Assinar]</a></nav></div></header>
<main><div class="strip hero">{hero}</div><div class="wrap"><h1 class="giant" id="brand" data-move="0.12">Sarah Rosa</h1></div>
<div class="search" role="search"><input id="q" placeholder="Buscar ensaio" aria-label="Buscar"><select id="tema" aria-label="Tema"><option value="">Todos os temas</option>{opt}</select><select id="tempo" aria-label="Tempo de leitura"><option value="0">Qualquer duração</option><option value="5">Até 5 min</option><option value="8">Até 8 min</option></select><output id="n">7 ensaios</output></div>
<section class="feed" id="novidades"><div class="bar"><span>Novidades</span><span class="g">Arraste para ver mais</span></div><div class="strip">{news}</div></section>
<section class="feature">{img(5)}<h2>A imaginação toma a palavra: o que um muro pode dizer sobre o poder</h2></section>
<article id="ensaio"><h2>Pensar é interromper o óbvio</h2><p>Toda ordem política gosta de parecer paisagem. Os horários, as hierarquias e as filas se apresentam como se sempre tivessem estado ali. A filosofia começa quando alguém pergunta quem desenhou essa paisagem, e a quem ela serve.</p><p>O poder não vive somente nos palácios. Ele passa pelo modo como falamos, pelo que temos vergonha de desejar e pelo cansaço que nos convence de que nada pode mudar. Por isso a obediência raramente depende apenas da força: ela se alimenta do medo e também da esperança de recompensa.</p><p>Em maio de 1968, os muros viraram página. Frases curtas, escritas às pressas, disputaram o direito de nomear o mundo. Não eram um programa de governo. Eram a prova de que a linguagem pertence também a quem não foi convidado a falar.</p><p>Liberdade, aqui, não é o isolamento de quem escolhe sozinho. É uma potência que cresce nos encontros. O que uma pessoa não consegue sustentar, muitas podem começar a inventar.</p></article>
<section class="spines" id="leituras" aria-label="Temas">{spines}</section>
<ol>{serv.replace("<li>","<li>")}</ol>
<section class="gal">{img(6)}{img(7)}{img(2)}{img(4)}{img(0)}{img(3)}</section>
<section class="cta"><div class="giant" data-move="0.5">Imaginação</div><p><a href="#novidades">[Começar agora]</a></p></section></main>
<footer id="carta"><div><div class="logo">Sarah Rosa</div><p>Blog de filosofia política. Ensaios sobre poder, desejo e vida em comum.</p></div><div>Receba as cartas<form id="news"><input type="email" required placeholder="Seu e-mail" aria-label="Seu e-mail"><button>[Enviar]</button></form><p id="msg" role="status"></p></div><nav><a href="#novidades">Ensaios</a><br><a href="#leituras">Leituras</a><br><a href="#ensaio">Sobre</a></nav><p class="legal">© 2026 Sarah Rosa, marca fictícia. Fotografias via Wikimedia Commons e Wikipédia: Tangopaso (domínio público); André Cros (CC BY-SA 4.0); George Garrigues (CC BY-SA 3.0). Exibidas em preto e branco e recortadas. Confira a licença na página de cada arquivo.</p></footer>
<script>{js}</script></body></html>"""
html=html.replace("<li_>","<li class='n'>").replace("</li_>","</li>").replace("</style>","header li{display:block;border:0;padding:0}</style>")
open('../public/sarah-rosa.html','w').write(html)
