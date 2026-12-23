cd /home/claude/real/hc
[ -z "$2" ] && flock /tmp/boss.lock timeout 300 python3 bsh.py erawan /tmp/hc/s1.png "idle,.1,.0,11,2.0,560;idle,.1,.7,11,2.0,680;idle,.1,1.571,11.5,2.0,720" 760
[ "$1" = h ] && flock /tmp/boss.lock timeout 300 python3 bsh.py erawan /tmp/hc/s2.png "idle,.1,.0,8,2.75,700;idle,.1,.75,8,2.75,640;idle,.1,3.6,11.5,2.0,620" 760
true
