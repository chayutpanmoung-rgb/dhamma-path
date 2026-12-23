cd /home/claude/real/hb; cp /home/claude/d3/out/d3.js /tmp/hb/d3/; cp -r /home/claude/d3/out/tex /tmp/hb/d3/
for k in $1; do cp /tmp/hb/web/lord$k.glb /tmp/hb/d3/char/lord$k.glb; flock /tmp/boss.lock timeout 400 python3 shoth.py /tmp/hb/s$k.jpg "over:$k:0:0 over:$k:0:0t" 390x780 | grep -E "FAIL|ERR"; done
python3 -c "
from PIL import Image
L=[Image.open(f'/tmp/hb/s{k}.jpg') for k in '$1'.split()];o=Image.new('RGB',(sum(i.width for i in L),L[0].height));x=0
for i in L: o.paste(i,(x,0));x+=i.width
o.save('/tmp/hb/sall.jpg',quality=88)"
