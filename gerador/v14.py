exec(open('v13.py').read())
import re
F192=open('ativos/fav192.txt').read();F180=open('ativos/fav180.txt').read()
tags=f'<link rel="icon" type="image/png" sizes="192x192" href="{F192}"><link rel="apple-touch-icon" href="{F180}">'
IG='<a href="https://www.instagram.com/serpolitica.sp/" target="_blank" rel="noopener">Instagram @serpolitica.sp</a>'
for n in ['ser-politica','edicoes','edicao','revista','arquivo','sobre','ensaio']:
    p=f'../public/{n}.html'; h=open(p).read()
    h=re.sub(r'<link rel="icon"[^>]*>','',h); h=h.replace('</head>',tags+'</head>',1)
    h,c=re.subn(r'<a href="sobre.html">Sobre</a></nav>','<a href="sobre.html">Sobre</a><br>'+IG+'</nav>',h)
    if n=='sobre': h=h.replace('<section class="cols"><span>Colofão</span>',f'<section class="cols"><span>Redes sociais</span><p>{IG}</p></section><section class="cols"><span>Colofão</span>')
    print(n,c,h.count('rel="icon"'),h.count('serpolitica.sp/')); open(p,'w').write(h)
