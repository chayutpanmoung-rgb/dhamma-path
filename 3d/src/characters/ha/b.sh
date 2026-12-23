# ปั้นเต็ม + ย่อ: bash b.sh lord1 lord2 lord3  (DRAFT=1 ภาพผ้าหยาบ)
cd /home/claude/real/ha; python3 asm.py || exit 1
for k in $@; do flock /tmp/boss.lock timeout 580 python3 lord.py $k > /tmp/ha/lc_$k.txt 2>&1; L=/tmp/ha/lc_$k.txt; if grep -q ^done $L; then grep -E "^done|^GRIP|^pat|^metal" $L; (cd /tmp/ha/gt && flock /tmp/boss.lock timeout 580 node boss.mjs $k | tail -9); else grep -E "Error|line [0-9]+|ไม่พบ" $L | tail -8; fi; done
