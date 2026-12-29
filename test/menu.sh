cd /home/claude/squeaky
python3 test/t.py /tmp/m.js test/m 390 844 1.5 2>&1 | head -5 | cut -c1-200; python3 test/t.py /tmp/m.js test/mp 1032 1376 .8 | grep ERR;python3 test/t.py /tmp/m.js test/ml 844 390 1.2 | grep ERR; python3 -c "
from PIL import Image
L=[Image.open(f'test/{n}.png').convert('RGB') for n in('m0','m1','mp0','ml0')];h=900;L=[i.resize((int(i.width*(h if i.height>600 else 460)/i.height),h if i.height>600 else 460)) for i in L];o=Image.new('RGB',(sum(i.width for i in L),h));x=0
for i in L:o.paste(i,(x,0));x+=i.width
o.save('test/m.png')"
