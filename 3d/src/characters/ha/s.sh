# ภาพในฉากสวรรค์จริง: bash s.sh lord1 ...
cd /home/claude/real/ha
for k in $@; do n=${k#lord}; cp /tmp/ha/web/$k.glb /tmp/ha/d3/char/
true
BK=$k NEAR="[0.15,2.7,1.45,1.25]" flock /tmp/boss.lock timeout 300 python3 shotb.py /tmp/ha/f/N_$k.jpg "over:$n:0:0" 640x780 | grep -E "FAIL|ERR"; done
