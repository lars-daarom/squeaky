#!/bin/bash
# meet.sh <cap of leeg> : alle 80 levels in twee helften, uitslag in /tmp/meet_*.log
cd /home/claude/squeaky;o=${1:+,{cap:$1\}}
for h in "0 39" "40 79";do set -- $h;(f=/tmp/w_$1.js;cat test/bot.js>$f;for i in $(seq $1 $2);do printf "\n---\nwindow.__r=await bot($i$o)">>$f;done;python3 test/t.py $f /tmp/w_$1_ 260 520 1 >/tmp/meet_$1.log 2>&1)& done;wait;echo klaar>/tmp/meet.klaar
