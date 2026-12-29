# opstartschermen voor iPhone en iPad, versie en offline-lijst
import os,json,hashlib,re
from PIL import Image
os.chdir('/home/claude/squeaky');os.makedirs('assets/start',exist_ok=True)
logo=Image.open('assets/ui/logo.webp').convert('RGBA');L=[]
for w,h,d in((375,667,2),(414,896,2),(375,812,3),(390,844,3),(393,852,3),(402,874,3),(420,912,3),(428,926,3),(430,932,3),(440,956,3),(744,1133,2),(820,1180,2),(834,1194,2),(834,1210,2),(1024,1366,2),(1032,1376,2)):
    im=Image.new('RGB',(w*d,h*d),(41,179,255));b=int(min(w*d*.80,h*d*.5));l=logo.resize((b,int(b*logo.height/logo.width)),Image.LANCZOS);im.paste(l,((w*d-b)//2,int(h*d*.44-l.height/2)),l);f=f'assets/start/{w}x{h}.jpg';im.save(f,quality=82,optimize=True)
    L.append(f'<link rel="apple-touch-startup-image" media="(device-width:{w}px) and (device-height:{h}px) and (-webkit-device-pixel-ratio:{d}) and (orientation:portrait)" href="{f}">')
s=open('index.html').read();s=re.sub(r'<!--start-->.*?(?=<link rel="preload")','<!--start-->\n'+'\n'.join(L)+'\n',s,flags=re.S);open('index.html','w').write(s)
K=['./','style.css','manifest.webmanifest']+sorted(os.path.join(r,f) for r in('src','vendor') for f in os.listdir(r) if f.endswith(('js','mjs')))+['assets/'+f for f in('allo.woff2','bo.bin','bo.json','lift.bin','lift.json','dingen.bin','puzzel.bin','wereld1.bin','h1_1.bin','h1_2.bin','h1_3.bin','icon-180.png','icon-192.png')]+sorted('assets/ui/'+f for f in os.listdir('assets/ui'))
v=hashlib.sha256()
for r,_,fs in sorted(os.walk('.')):
    if any(x in r for x in('.git','test','blender')):continue
    for f in sorted(fs):
        if f!='sw.js':v.update(open(os.path.join(r,f),'rb').read())
open('sw.js','w').write(open('blender/sw.sjabloon.js').read().replace('__VERSIE__',v.hexdigest()[:10]).replace('__KERN__',json.dumps(K)));print('versie',v.hexdigest()[:10],len(K),sum(os.path.getsize(k) for k in K if k!='./')/1e6,'MB kern')
