exec(open('v3.py').read())
dark='<style>:root{--k:#F1E6CC;--w:#0B0807;--g:#C9A24B;--l:#4A3426;color-scheme:dark}.feature{background:#5B3A24}footer{background:#0B0807;border-top:1px solid #4A3426}.spines .sp{box-shadow:inset 0 0 0 1px #C9A24B}.book .cover{box-shadow:inset 0 0 0 1px rgba(201,162,75,.55)}</style></head>'
for f in ('../public/sarah-rosa.html','../public/edicoes.html'):
    h=open(f).read().replace('--c:#17110D','--c:#2A201A').replace('</head>',dark,1)
    open(f,'w').write(h)
