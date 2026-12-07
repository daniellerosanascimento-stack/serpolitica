exec(open('v10.py').read())
exec(open('finallogo.py').read())
import re
for name in ('ser-politica','edicoes'):
    path=f'../public/{name}.html'; h=open(path).read()
    h,m=re.subn(r'(<a class="logo"[^>]*>)Ser Política</a>',r'\1<span class="lg" role="img" aria-label="Ser Política"></span></a>',h)
    h=h.replace('<div class="logo">Ser Política</div>','<div class="logo"><span class="lg" role="img" aria-label="Ser Política"></span></div>')
    css=(f'<style>:root{{--logo:url({LOGO})}}.lg{{display:block;aspect-ratio:{RATIO:.4f};background:var(--logo) center/contain no-repeat}}'
     'header{mix-blend-mode:normal!important;background:linear-gradient(#0B0807 45%,#0B080700);align-items:start}'
     'header .logo{transform:none!important}header .logo .lg{width:132px}footer .logo{transform:none!important}footer .logo .lg{width:min(520px,80vw)}'
     '@media(max-width:760px){header .logo .lg{width:100px}}</style></head>')
    h=h.replace('</head>',f'<link rel="icon" href="{ICON}">'+css,1)
    print(name,m); open(path,'w').write(h)
