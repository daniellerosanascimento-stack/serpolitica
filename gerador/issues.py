exec(open('build.py').read())
main=open('../public/sarah-rosa.html').read()
main=main.replace('<div class="right">','<div class="right"><a href="edicoes.html">[Edições]</a>')
open('../public/sarah-rosa.html','w').write(main)
head=main[:main.index('<main>')].replace('href="#','href="sarah-rosa.html#').replace('sarah-rosa.html#"','sarah-rosa.html"')
head=head.replace('<title>Sarah Rosa · Filosofia política','<title>Edições · Sarah Rosa')
foot=main[main.index('<footer'):main.index('<script>')].replace('href="#','href="sarah-rosa.html#')
E=[("#7AA17B","Muros que pensam",6,[0,1,2]),("#828282","Obediência e recusa",5,[3,6,0]),("#7A7BA1","A imaginação no poder",7,[2,0,5]),("#9C7A9F","O comum",4,[5,7,4]),("#A0897A","Alegria política",1,[1,4,7])]
books=""
for i,(c,t,p,es) in enumerate(E):
    books+=f'<button class="book" style="--c:{c}" data-i="{i}" aria-label="Edição {i+1}: {t}" aria-pressed="false"><span class="b3d"><span class="spine"><i>Sarah Rosa</i><i>{t}</i><i>Nº0{i+1}</i></span><span class="cover"><span class="mast">SARAH</span><span class="meta"><i>Sarah Rosa</i><i>Edição Nº0{i+1}</i></span>{img(p,cap=False)}<span class="tit">{t}</span></span></span></button>'
panels="".join(f'<div class="panel" id="p{i}" hidden><h2>Nº0{i+1} · {t}</h2><ul>'+"".join(f'<li><a href="sarah-rosa.html#ensaio">{T[e]}</a></li>' for e in es)+'</ul></div>' for i,(c,t,p,es) in enumerate(E))
extra="""<style>
.shelf{overflow-x:auto;overflow-y:hidden;--h:min(76vh,620px,40vw);--w:calc(var(--h)*.65);display:flex;justify-content:safe center;align-items:center;gap:12px;min-height:calc(var(--h) + 100px);padding:20px 40px}
.book{min-width:0;flex:0 0 calc(var(--w)*.52);height:var(--h);background:none;border:0;padding:0 0 0 22px;perspective:1100px;cursor:pointer;font:inherit;text-align:left;color:#000;transition:flex-basis .6s;position:relative}
.b3d{display:block;position:relative;width:var(--w);height:var(--h);transform-style:preserve-3d;transform-origin:left center;transform:rotateY(42deg);transition:transform .6s}
.cover{position:absolute;inset:0;background:var(--c);display:flex;flex-direction:column;padding:5%;container-type:inline-size}
.spine{position:absolute;top:0;bottom:0;right:100%;width:24px;background:var(--c);filter:brightness(.82);transform-origin:right;transform:rotateY(-90deg);display:flex;flex-direction:row;justify-content:space-between;align-items:center;padding:12px 0;writing-mode:vertical-rl;font-size:12px;white-space:nowrap}
i{font-style:normal}.mast{font-family:Anton,Impact,sans-serif;font-size:31cqw;line-height:1.1;transform:skewX(-12deg);padding-left:2cqw}
.meta{display:flex;justify-content:space-between;font-size:4cqw;margin-bottom:3cqw}.cover .ph{display:block;margin:0;flex:1;min-height:0}.cover .ph img{position:absolute;inset:0}
.tit{font-size:11cqw;line-height:1;height:26cqw;padding-top:3cqw}
.book:hover,.book:focus-visible,.book.on{flex-basis:calc(var(--w) + 30px);z-index:2}.book:hover .b3d,.book:focus-visible .b3d,.book.on .b3d{transform:rotateY(7deg)}
.shelf:has(.book:hover) .book.on:not(:hover){flex-basis:calc(var(--w)*.52);z-index:0}.shelf:has(.book:hover) .book.on:not(:hover) .b3d{transform:rotateY(42deg)}
.panel{margin:0 20px 70px}.panel h2{font-weight:400;font-size:36px;margin-bottom:16px}.panel ul{list-style:none;border-top:1px solid}.panel li{display:block;padding:18px 0;border-bottom:1px solid;font-size:22px}
footer{background:#828282;min-height:70vh;align-content:space-between}footer .logo{font-size:clamp(44px,9vw,130px);display:inline-block;white-space:nowrap}footer input{background:none}footer input::placeholder{color:#000}footer>div:first-child{grid-column:span 2}footer .legal{border-color:#000}
@media(max-width:760px){.shelf{--w:68vw;--h:105vw;justify-content:flex-start;overflow-x:auto;padding:20px}.book,.shelf:has(.book:hover) .book.on:not(:hover){flex-basis:calc(var(--w)*.55)}.book.on,.book:hover{flex-basis:calc(var(--w) + 20px)}footer>div:first-child{grid-column:auto}}
@media(prefers-reduced-motion:reduce){.book,.b3d{transition:none}}
</style>"""
js2="""<script>
const $=s=>document.querySelector(s),$$=s=>[...document.querySelectorAll(s)];
$('#menu').onclick=e=>e.target.setAttribute('aria-expanded',$('header').classList.toggle('open'));
$$('.book').forEach(b=>b.onclick=()=>{$$('.book').forEach(n=>{n.classList.toggle('on',n===b);n.setAttribute('aria-pressed',n===b)});$$('.panel').forEach(p=>p.hidden=p.id!=='p'+b.dataset.i);b.scrollIntoView({block:'nearest',inline:'center'})});
$('#news').onsubmit=e=>{e.preventDefault();$('#msg').textContent='Demonstração: o envio ainda não está conectado.'};
</script>"""
credits_=" ".join([])
html=head.replace('</head>',extra+'</head>')+f'<main><h1 style="position:absolute;left:-999em">Edições</h1><div class="shelf">{books}</div>{panels}</main>'+foot+js2+'</body></html>'
open('../public/edicoes.html','w').write(html)
