# Gera o site inteiro em ../public a partir de content/ (ensaios e edições).
import os,shutil,sys
AQUI=os.path.dirname(os.path.abspath(__file__)); RAIZ=os.path.dirname(AQUI); os.chdir(AQUI)
PUB=os.path.join(RAIZ,'public')
shutil.rmtree(PUB,ignore_errors=True); os.makedirs(PUB)
exec(open('v14.py',encoding='utf-8').read())
for lixo in ('sarah-rosa.html',):
    try: os.remove(os.path.join(PUB,lixo))
    except OSError: pass
up=os.path.join(RAIZ,'uploads')
if os.path.isdir(up): shutil.copytree(up,os.path.join(PUB,'uploads'))
shutil.copy(os.path.join(PUB,'ser-politica.html'),os.path.join(PUB,'index.html'))
open(os.path.join(PUB,'.nojekyll'),'w').close()
if os.path.exists(os.path.join(RAIZ,'CNAME')): shutil.copy(os.path.join(RAIZ,'CNAME'),PUB)
print('Site gerado em',PUB,'-',len(os.listdir(PUB)),'itens')
