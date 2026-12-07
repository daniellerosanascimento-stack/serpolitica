exec(open('v5.py').read())
def ren(h):
    def mast(mm):
        n=mm.group(1)
        return f'<span class="mast">Ser<br>Política</span>'
    # capas: nome da revista + faixa do período
    def cover(mm):
        block=mm.group(0); n=mm.group(2)
        block=block.replace(mm.group(1),'<span class="mast">Ser<br>Política</span>')
        return block.replace('<span class="meta">',f'<span class="period" style="font-size:{min(17,125/len(n)):.1f}cqw">{n}</span><span class="meta">')
    h=re.sub(r'(<span class="mast" style="[^"]*">([^<]*)</span>)<span class="meta">',cover,h)
    h=h.replace('sarah-rosa.html','ser-politica.html').replace(', marca fictícia.','.')
    return h.replace('Sarah Rosa','Ser Política')
css=('<style>.cover .mast{font-size:23cqw!important;line-height:1.12!important;text-transform:uppercase;padding-top:2cqw}'
 '.cover .period{display:block;font-family:Anton,Impact,sans-serif;text-transform:uppercase;line-height:1.5;text-align:center;background:#F1E6CC;color:#17110D;margin:2cqw -5% 3cqw;white-space:nowrap}'
 '.cover .tit{padding-top:2cqw!important}.tit i{font-size:4.8cqw!important;padding:1cqw 0!important}'
 '.logo{font-size:30px!important;white-space:nowrap}footer .logo{font-size:clamp(40px,8vw,120px)!important}#brand{line-height:1.3;font-size:23vw!important}.hero{min-height:0!important;padding-top:10px!important}.hero .card .ph{height:calc(var(--h)*.62)}@media(min-width:761px){.shelf .book{flex-basis:calc(var(--w)*.8)}.shelf .book:hover,.shelf .book:focus-visible,.shelf .book.on{flex-basis:calc(var(--w) + 30px)}.shelf:has(.book:hover) .book.on:not(:hover){flex-basis:calc(var(--w)*.8)}}</style></head>')
for src,dst in (('sarah-rosa','ser-politica'),('edicoes','edicoes')):
    h=ren(open(f'../public/{src}.html').read()).replace('</head>',css,1)
    open(f'../public/{dst}.html','w').write(h)
