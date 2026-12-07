exec(open('v4.py').read())
import re
PER=["Clássica","Medieval","Moderna","Contemporânea"]
def navs(h):
    def ul(items,href): return "<ul>"+"".join(f"<li class='n'><a href='{href}'>{x}</a></li>" for x in items)+"</ul>"
    a=h.index('<header>');z=h.index('<div class="right">')
    new=('<header><a class="logo" href="sarah-rosa.html">Sarah Rosa</a><nav><a href="sarah-rosa.html#novidades"><strong>Ensaios</strong></a>'+ul(["Poder","Desejo","Liberdade","Comum","Revolta"],"sarah-rosa.html#novidades")+'</nav><nav><a href="edicoes.html"><strong>Edições</strong></a>'+ul(PER,"edicoes.html")+'</nav>')
    return h[:a]+new+h[z:]
HEAD="""<style>
header{position:fixed;inset:0 0 auto 0;z-index:20;mix-blend-mode:difference;color:#fff}header ul{color:#bbb;max-height:4.05em;overflow:hidden;transition:max-height .45s ease;-webkit-mask-image:linear-gradient(#000 45%,transparent);mask-image:linear-gradient(#000 45%,transparent)}
header nav:hover ul,header nav:focus-within ul,header.open ul{max-height:12em;-webkit-mask-image:none;mask-image:none}header li a:hover{color:#fff;opacity:1}
header.open{mix-blend-mode:normal;background:#0B0807}main{display:block;padding-top:90px}
</style></head>"""
SM="""<style>
footer>*{min-width:0}footer input{width:0}.hero .card span{opacity:.6;transition:opacity .25s}.hero .card span::before{content:attr(data-date);display:block;font-size:12px;opacity:0;transition:opacity .25s;margin-bottom:6px}
.hero .card:hover span,.hero .card:focus-visible span{opacity:1}.hero .card:hover span::before,.hero .card:focus-visible span::before{opacity:1}.card:hover{opacity:1}
.item{transition:opacity .25s}.item:hover{opacity:.45}.strip{cursor:grab}
#brand,.cta .giant{transform:skewX(-12deg);will-change:translate}#brand{font-size:30vw}.wrap{border-bottom:1px solid var(--l)}
.feature .side{display:flex;flex-direction:column;justify-content:space-between;gap:30px}.thumbs{display:grid;grid-template-columns:repeat(4,1fr);gap:20px;align-items:end}
.thumbs button{border:0;padding:0;background:var(--l);cursor:pointer;height:120px;opacity:.4;transition:opacity .3s,height .3s;overflow:hidden}.thumbs button:nth-child(3){height:190px}.thumbs button:hover,.thumbs button:focus-visible,.thumbs button.on{opacity:1;height:210px}.thumbs img{width:100%;height:100%;object-fit:cover;filter:grayscale(1)}
.feature .ph img,.tint img{mix-blend-mode:multiply}.tint{background:#C9A24B!important}
.issue{display:grid;grid-template-columns:1fr 1.2fr 1.2fr 1fr;gap:20px;padding:80px 20px}.word{position:sticky;top:0;height:100vh;display:flex;align-items:center;font-size:clamp(28px,4.6vw,72px)}.word.r{justify-content:flex-end}
.col{display:flex;flex-direction:column;gap:60px}.col+.col{padding-top:220px}.col .ph{height:420px;margin-bottom:10px}.col .ph:nth-of-type(1){width:100%}.col a:nth-child(2) .ph{height:300px}.col figcaption{display:none}.col .ph img{transition:scale .6s}.col a:hover .ph img{scale:1.05}
.pin{height:320vh}.pin .stick{position:sticky;top:0;height:100vh;display:flex;align-items:center}.pin .spines{flex:1;margin:0 20px;height:70vh}
.since{overflow:hidden;white-space:nowrap;border-block:1px solid var(--l);padding:14px 0}.since div{display:inline-block;animation:run 24s linear infinite;font-family:Anton,Impact,sans-serif;text-transform:uppercase;font-size:44px}@keyframes run{to{transform:translateX(-50%)}}
@media(max-width:760px){.issue{grid-template-columns:1fr 1fr}.word{grid-column:1/-1;position:static;height:auto}.word.r{grid-row:1;grid-column:2;justify-content:flex-end}.word:first-child{grid-row:1;grid-column:1}.col .ph{height:230px}.col+.col{padding-top:80px}.col a:nth-child(2) .ph{height:170px}.pin{height:auto}.pin .stick{position:static;height:auto}.pin .spines{height:620px;margin-block:60px}.thumbs button,.thumbs button:hover,.thumbs button.on{height:90px}}
@media(prefers-reduced-motion:reduce){.since div{animation:none}.pin{height:auto}.pin .stick{position:static;height:auto;padding:60px 0}}
</style></head>"""
JS="""<script>(()=>{const q=s=>document.querySelector(s),all=s=>[...document.querySelectorAll(s)],calm=matchMedia('(prefers-reduced-motion:reduce)').matches;
all('.hero .card span').forEach((s,i)=>s.dataset.date='Há '+(i+1)+(i?' semanas':' semana'));
if(!calm)all('.strip').forEach(s=>[...s.children].forEach(c=>{const n=c.cloneNode(true);n.dataset.clone=1;n.tabIndex=-1;n.setAttribute('aria-hidden','true');s.append(n)}));
const th=all('.thumbs button'),main=q('.feature figure');th.forEach(b=>{const go=()=>{const i=b.querySelector('img'),m=main.querySelector('img');if(i&&m){m.src=i.src;m.alt=b.dataset.alt;const a=main.querySelector('figcaption a');a.textContent=b.dataset.cap;a.href=b.dataset.page}th.forEach(x=>x.classList.toggle('on',x===b))};b.onmouseenter=b.onclick=b.onfocus=go});
if(calm)return;const pin=q('.pin'),sp=all('.sp');let last=-1;
const move=()=>{q('#brand').style.translate=(-scrollY*.9%(q('#brand').offsetWidth/2))+'px';const c=q('.cta .giant'),r=c.parentElement.getBoundingClientRect();c.style.translate=((r.top-innerHeight)*.7)+'px';
if(innerWidth>760){const p=pin.getBoundingClientRect(),i=Math.max(0,Math.min(3,Math.floor(-p.top/(p.height-innerHeight)*4)));if(p.top<=0&&p.bottom>=innerHeight&&i!==last){last=i;sp.forEach((n,k)=>{n.classList.toggle('on',k===i);n.setAttribute('aria-expanded',k===i)})}}};
addEventListener('scroll',move,{passive:true});move()})();</script></body>"""
m=open('../public/sarah-rosa.html').read()
def rep(a,b):
    global m
    assert a in m,a[:40]; m=m.replace(a,b,1)
m=navs(m)
rep('data-move="0.12">Sarah Rosa<','>Sarah Rosa Sarah Rosa<')
m=m.replace('data-move="0.5">Imaginação<','>Imaginação Imaginação Imaginação<')
rep('if(p>=s.scrollWidth-s.clientWidth)p=0;','const half=s.scrollWidth/2;if(p>=half)p-=half;')
rep('n+=ok});','if(i.dataset.clone&&(q||t||m))i.style.display="none";n+=ok&&!i.dataset.clone});')
# destaque com miniaturas
a=m.index('<section class="feature">');z=m.index('</section>',a)
h2=re.search(r'<h2>.*?</h2>',m[a:z]).group(0)
tb=""
for k,i in enumerate([5,6,2,7]):
    s,al,c=P[i];s=s.replace("'","%27");pg=s.split('?')[0].replace('Special:FilePath/','File:')
    tb+=f'<button class="{"on" if k==0 else ""}" aria-label="{al}" data-alt="{al}" data-cap="{al} · {c}" data-page="{pg}"><img src="{s}" alt="" loading="lazy" onerror="this.remove()"></button>'
m=m[:a]+f'<section class="feature">{img(5)}<div class="side">{h2}<div class="thumbs">{tb}</div></div>'+m[z:]
# seção fixa lateral
def c(i,t): return f'<a href="#ensaio">{img(i,cap=False)}<p>{t}</p></a>'
issue=f'<section class="issue"><div class="word">Edição</div><div class="col">{c(0,T[0])}{c(2,T[2])}{c(4,T[4])}</div><div class="col">{c(1,T[1])}{c(3,T[3])}{c(7,T[5])}</div><div class="word r">Nº04</div></section>'
a=m.index('<section class="spines"');z=m.index('</section>',a)+10
m=m[:a]+issue+'<div class="pin"><div class="stick">'+m[a:z]+'</div></div>'+m[z:]
rep('<section class="cta">','<div class="since" aria-hidden="true"><div>'+'Desde 2026 &nbsp; '*16+'</div></div><section class="cta">')
rep('<input type="email"','<input placeholder="Nome" aria-label="Nome"><input type="email"')
# créditos
m=m.replace('</head>',HEAD[:-7]+SM,1).replace('</body>',JS,1)
open('../public/sarah-rosa.html','w').write(m)
e=navs(open('../public/edicoes.html').read()).replace('</head>',HEAD,1)
open('../public/edicoes.html','w').write(e)
