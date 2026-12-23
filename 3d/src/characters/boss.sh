# ปั้น + ย่อ: bash boss.sh "boss1,boss8"
cd /home/claude/real; for k in ${1//,/ }; do (timeout 400 python3 boss.py $k > lc_$k.txt 2>&1) & done; wait
for k in ${1//,/ }; do echo "$k: $(grep -E '^[A-Za-z]*Error|^done' lc_$k.txt | tail -1)"; grep -q ^done lc_$k.txt || grep -E 'line [0-9]+|ไม่พบ' lc_$k.txt | tail -4; done
cd gt && node boss.mjs $1
