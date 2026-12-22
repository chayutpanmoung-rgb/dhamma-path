cd /home/claude/real; timeout 500 python3 mk2.py > log2.txt 2>&1; grep -E "Error|error|low tri|^done|loops|line [0-9]" log2.txt | grep -v INFO | tail -6; bash v.sh
