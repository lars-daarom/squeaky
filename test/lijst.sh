#!/bin/bash
# lijst.sh naam n n n ... : testspeler over losse levels
k=$1;shift;f=/tmp/v_$k.js;cat test/bot.js>$f;for i in $*;do printf "\n---\nwindow.__r=await bot($i)">>$f;done;python3 test/t.py $f /tmp/v_${k}_ 300 600 1 2>&1 | cut -c1-440
