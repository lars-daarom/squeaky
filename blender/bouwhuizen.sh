#!/bin/bash
# alle 80 huizen opnieuw, twee tegelijk
cd /home/claude/squeaky/blender
doe(){ w=$1;n=$2;if [ $w = 1 ];then x=huis$n;else x=huis${w}_$n;fi;python3 wereld.py $x >/tmp/h_${w}_$n.log 2>&1 && node lod.mjs $x:h${w}_$n >>/tmp/h_${w}_$n.log 2>&1 && echo ok ${w}_$n || echo FOUT ${w}_$n;rm -f uit/$x.blend uit/$x.blend1;}
export -f doe
for w in ${1:-1 2 3 4 5 6 7 8};do for n in 1 2 3 4 5 6 7 8 9 10;do echo $w $n;done;done | xargs -P2 -L1 bash -c 'doe $0 $1'
echo KLAAR
