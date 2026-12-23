cd /home/claude/real/hb; mkdir -p /tmp/hb/web
for k in $1; do flock /tmp/boss.lock timeout 580 python3 lord.py lord$k > /tmp/hb/lc$k.txt 2>&1; grep -E "Error|^  File \"<|castb\"|fin2b\", line|^done|^metal|GRIP|ไม่พบ|^pat|LORD" /tmp/hb/lc$k.txt | tail -12| cut -c1-300; grep -q ^done /tmp/hb/lc$k.txt && (cd gt; flock /tmp/boss.lock timeout 580 node lord.mjs lord$k | grep -v prune); done
