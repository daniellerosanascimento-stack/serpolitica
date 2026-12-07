exec(open('issues.py').read())
import re
K,R,Y,Br,PAP='#17110D','#8E2A1E','#C9A24B','#5B3A24','#F1E6CC'
ED=[("Clássica",K,PAP,0,"Da pólis grega à república romana",[("A justiça na cidade","Platão e a pergunta sobre quem deve governar."),("O animal político","Aristóteles, a pólis e a vida em comum."),("Democracia e quem fica de fora","Cidadania em Atenas: mulheres, escravizados e estrangeiros."),("A coisa pública","Cícero, a república e o dever cívico.")]),
("Medieval",Br,PAP,2,"Fé, lei e autoridade",[("Duas cidades","Agostinho e os limites da ordem terrena."),("A cidade virtuosa","Al-Farabi e o governo do saber."),("Lei e bem comum","Tomás de Aquino e a legitimidade do governo."),("Quem manda: o papa ou o povo?","Marsílio de Pádua e a autonomia do poder civil.")]),
("Moderna",R,PAP,3,"Estado, contrato e liberdade",[("Conservar o poder","Maquiavel, conflito, fortuna e virtù."),("Medo e soberania","Hobbes e o preço da segurança."),("A multidão livre","Espinosa, os afetos e a democracia."),("O contrato e a vontade geral","Rousseau e a desigualdade.")]),
("Contemporânea",Y,K,5,"Poder, resistência e vida em comum",[("Trabalho e emancipação","Marx e a crítica da economia política."),("Agir em público","Arendt, ação, totalitarismo e liberdade."),("O poder nos detalhes","Foucault, disciplina e resistência."),("Desejo e política","Deleuze e Guattari contra o desejo reduzido à falta.")])]
def pal(s):
    for a,b in [('--k:#000;--w:#fff;--g:#828282;--l:#BFBFBF',f'--k:{K};--w:{PAP};--g:{Br};--l:#C8B48A'),('background:#828282',f'background:{Br};color:{PAP}'),('background:#A0897A',f'background:{R};color:{PAP}'),('background:#fff;font-size:10px',f'background:{PAP};color:{K};font-size:10px'),('filter:grayscale(1) contrast(1.1)','filter:grayscale(1) sepia(.35) contrast(1.1)'),('color:#000',f'color:{K}'),('border-color:#000',f'border-color:{PAP}')]: s=s.replace(a,b)
    return s.replace('</style>',f'input,select,button{{color:inherit}}select option{{color:{K};background:{PAP}}}footer input::placeholder{{color:{PAP}}}footer input{{background:none}}footer{{background:{K};color:{PAP}}}</style>')
# edições
books=panels=""
exec(open('texts.py').read())
ED=[(n,c,fg,p,SUBS[j] or sub,[(e[1],re.sub('<[^>]+>','',e[2])) for e in E if e[0]==j]) for j,(n,c,fg,p,sub,th) in enumerate(ED)]
for i,(n,c,fg,p,sub,th) in enumerate(ED):
    books+=f'<button class="book" style="--c:{c};color:{fg}" data-i="{i}" aria-label="Edição {i+1}: {n}" aria-pressed="false"><span class="b3d"><span class="spine"><i>Sarah Rosa</i><i>{n}</i><i>Nº0{i+1}</i></span><span class="cover"><span class="mast" style="font-size:{min(28,180/len(n)):.1f}cqw">{n}</span><span class="meta"><i>Filosofia política</i><i>Nº0{i+1}</i></span>{img(p,cap=False)}<span class="tit">{"".join(f"<i>{a}</i>" for a,b in th)}</span></span></span></button>'
    panels+=f'<div class="panel" id="p{i}" hidden><h2>{n}</h2><ul>'+"".join(f'<li>{a}</li>' for a,b in th)+'</ul></div>'
h=open('../public/edicoes.html').read()
a=h.index('<div class="shelf">');z=h.index('</main>')
h=h[:a]+f'<div class="shelf">{books}</div>{panels}'+h[z:]
h=pal(h).replace('</style></head>','.cover .mast{display:block;line-height:1.35;white-space:nowrap}.cover .tit{display:block;height:auto;padding-top:3cqw}.tit i{display:block;font-size:5.4cqw;line-height:1.2;padding:1.4cqw 0;border-top:1px solid}</style></head>')
open('../public/edicoes.html','w').write(h)
# início
m=open('../public/sarah-rosa.html').read()
sp="".join(f'<button class="sp{" on" if i==0 else ""}" style="--c:{c};color:{fg}" aria-expanded="{str(i==0).lower()}"><b>Nº0{i+1}</b><span class="t">{n}</span><span class="d">{sub}: {", ".join(t[0].lower() for t in th[:3])}.</span></button>' for i,(n,c,fg,p,sub,th) in enumerate(ED))
a=m.index('<section class="spines"');a=m.index('>',a)+1;z=m.index('</section>',a)
m=m[:a]+sp+m[z:]
m=pal(m).replace('</style></head>',f'.feature h2{{color:{PAP}}}.spines .sp{{box-shadow:inset 0 0 0 1px {Br}}}</style></head>')
open('../public/sarah-rosa.html','w').write(m)
