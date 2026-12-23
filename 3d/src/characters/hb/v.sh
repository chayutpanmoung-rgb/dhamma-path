cd /home/claude/real/hb
A="idle,.1,.0,6.9,1.06,420;idle,.1,.7,6.9,1.06,360;idle,.1,-1.3,6.9,1.06,360;idle,.1,3.14,6.9,1.06,360;walk,.25,.5,6.9,1.06,360;walk,.75,-.9,6.9,1.06,360"
F="idle,.1,.0,1.3,1.50,560;idle,.1,.7,1.9,1.62,480;idle,.1,-1.0,1.9,1.62,480;idle,.1,2.6,1.9,1.62,480"
for k in $1; do flock /tmp/boss.lock timeout 200 python3 bsh.py lord$k /tmp/hb/a$k.png "$A" 900; flock /tmp/boss.lock timeout 200 python3 bsh.py lord$k /tmp/hb/b$k.png "$F" 760; done
