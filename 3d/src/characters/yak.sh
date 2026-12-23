# ปั้น + ย่อ ยักษ์ลูกน้อง: bash yak.sh
cd /home/claude/real; flock /tmp/boss.lock timeout 400 python3 yak.py yak > lc_yak.txt 2>&1; echo "yak: $(grep -E '^[A-Za-z]*Error|^done|^lip|^GRIP' lc_yak.txt)"; grep -q ^done lc_yak.txt || grep -E 'line [0-9]+|ไม่พบ' lc_yak.txt | tail -5
cd gt && node yak.mjs yak | grep -v prune
