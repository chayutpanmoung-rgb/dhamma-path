# ภาพร่าง: bash q.sh lord1 lord2 lord3
cd /home/claude/real/ha; python3 asm.py || exit 1
for k in $@; do flock /tmp/boss.lock timeout 580 python3 lord.py $k quick > /tmp/ha/q_$k.txt 2>&1; echo "$k: $(grep -E "Error|QUICKOK|line [0-9]+, in|gripdeg|ไม่พบ" /tmp/ha/q_$k.txt | tail -5 | cut -c1-400)"; done
