cd /home/claude/d3; python3 - <<'P'
r=lambda f:open('src/'+f).read()
open('src/ws.js','w').write(r('ws_head.js')+r('ws_eng.js').replace('/*PART_B*/\n',r('ws_b.js'))+r('ws_dress.js'))
P
bash build.sh
