import os,re,glob,html as _h
import yaml
_ROOT=os.path.abspath('..')
PNAMES=["Clássica","Medieval","Moderna","Contemporânea"]
def _read(p):
    t=open(p,encoding='utf-8').read().lstrip('﻿')
    m=re.match(r'---\s*\n(.*?)\n---\s*\n?(.*)',t,re.S)
    return ((yaml.safe_load(m.group(1)) or {}),m.group(2).strip()) if m else ({},t.strip())
def _inline(s):
    s=_h.escape(s,quote=False)
    s=re.sub(r'\[([^\]]+)\]\(((?:https?://|mailto:)[^)\s]+)\)',lambda m:f'<a href="{m.group(2)}" target="_blank" rel="noopener">{m.group(1)}</a>',s)
    s=re.sub(r'\*\*(.+?)\*\*',r'<strong>\1</strong>',s); s=re.sub(r'(?<![\*\w])\*(?!\s)(.+?)(?<!\s)\*(?!\*)',r'<em>\1</em>',s)
    return s.replace('\n','<br>')
def md_blocks(b):
    out=[]
    for blk in re.split(r'\n\s*\n',b.strip()):
        blk=blk.strip()
        if not blk: continue
        m=re.match(r'(#{1,6})\s+(.*)',blk)
        if m: out.append(f'<h3>{_inline(m.group(2))}</h3>')
        elif all(l.lstrip().startswith(('- ','* ')) for l in blk.split('\n')): out.append('<ul>'+''.join(f'<li>{_inline(l.lstrip()[2:])}</li>' for l in blk.split('\n'))+'</ul>')
        elif blk.startswith('>'): out.append('<blockquote>'+_inline(re.sub(r'^>\s?','',blk,flags=re.M))+'</blockquote>')
        else: out.append(f'<p>{_inline(blk)}</p>')
    return out
def _per(v):
    if isinstance(v,int): return min(max(v,0),3)
    v=str(v).strip()
    for i,n in enumerate(PNAMES):
        if v.lower()==n.lower() or v==str(i): return i
    print('AVISO: período desconhecido:',v); return 0
_it=[]
for f in sorted(glob.glob(_ROOT+'/content/ensaios/*.md')):
    fm,b=_read(f)
    if not fm.get('titulo'): print('AVISO: sem título:',f); continue
    if fm.get('rascunho'): continue
    bl=md_blocks(b)
    try: minutos=int(fm.get('minutos') or max(1,round(len(b.split())/180)))
    except Exception: minutos=5
    try: foto=int(fm.get('foto') or 0)%8
    except Exception: foto=0
    _it.append(dict(p=_per(fm.get('periodo',0)),t=str(fm['titulo']),d=_inline(str(fm.get('linha_fina') or '')),bl=bl,q=_inline(str(fm.get('frase') or '')),m=minutos,au=str(fm.get('autor') or 'Redação Ser Política'),foto=foto,fp=str(fm.get('foto_propria') or ''),ordem=float(fm.get('ordem') or 99),data=str(fm.get('data') or '2026-01-01'),slug=os.path.splitext(os.path.basename(f))[0]))
_it.sort(key=lambda x:(x['p'],x['ordem'],x['data'],x['t']))
E=[(x['p'],x['t'],x['d'],x['bl'][0] if x['bl'] else '',x['bl'][1] if len(x['bl'])>1 else '',x['q'],x['m']) for x in _it]
EX=_it
N=len(E)
if N==0: raise SystemExit('Nenhum ensaio encontrado em content/ensaios')
RECENT=sorted(range(N),key=lambda k:(EX[k]['data']),reverse=True)
ISS=['']*4; SUBS=['']*4
for f in sorted(glob.glob(_ROOT+'/content/edicoes/*.md')):
    fm,b=_read(f); i=min(max(int(fm.get('ordem',1))-1,0),3); ISS[i]=_inline(' '.join(b.split())); SUBS[i]=str(fm.get('subtitulo') or '')
