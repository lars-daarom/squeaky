#!/bin/bash
# alles.sh van tot  : testspeler over een reeks levels
f=/tmp/v_$1.js;cat test/bot.js>$f;for i in $(seq $1 $2);do printf "\n---\nwindow.__r=await bot($i)">>$f;done;python3 test/t.py $f /tmp/v_$1_ 300 600 1
