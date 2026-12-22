cd /home/claude/real; q(){ for k in "$@"; do timeout 280 python3 cast.py $k > lc_$k.txt 2>&1; done; }; q ${1//,/ } & q ${2//,/ } & wait
for k in ${1//,/ } ${2//,/ }; do echo "$k: $(grep -E '^[A-Za-z]*Error|^done' lc_$k.txt | tail -1)"; grep -q ^done lc_$k.txt || grep -E 'line [0-9]+' lc_$k.txt | tail -3; done
