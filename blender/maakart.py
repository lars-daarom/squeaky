# losse pagina-versie zonder service worker: huizen gebundeld per wereld, bewoners in een bestand. Gebruik: maakart.py <doelmap>
import os,re,json,sys,shutil,base64
Z='/home/claude/squeaky/';A=sys.argv[1].rstrip('/')+'/'
oud=open(A+'index.html').read();shim=re.search(r'<script>/\* de tien huizen.*?</script>',oud,re.S).group(0)
g=open(Z+'src/game.js').read();oudg=open(A+'src/game.js').read()
imp=lambda s:next(l for l in s.split('\n') if 'meshopt_decoder' in l and 'import' in l)
g=g.replace(imp(g),imp(oudg))
for f in os.listdir(Z+'src'):shutil.copy(Z+'src/'+f,A+'src/'+f)
open(A+'src/game.js','w').write(g);shutil.copy(Z+'style.css',A+'style.css')
shutil.rmtree(A+'assets/ui');shutil.copytree(Z+'assets/ui',A+'assets/ui')
for f in os.listdir(A+'assets'):
    if os.path.isfile(Z+'assets/'+f):shutil.copy(Z+'assets/'+f,A+'assets/'+f)
shutil.copy(Z+'assets/puzzel.bin',A+'assets/puzzel.bin')
K={}
for w in range(1,9):
    b=b''
    for n in range(1,11):d=open(f'{Z}assets/h{w}_{n}.bin','rb').read();K[f'h{w}_{n}']=[w,len(b),len(d)];b+=d
    open(f'{A}assets/huizen{w}.bin','wb').write(b)
i=shim.index('const K=')+8;_,e=json.JSONDecoder().raw_decode(shim[i:]);shim=shim[:i]+json.dumps(K,separators=(',',':'))+shim[i+e:]
s=open(Z+'index.html').read();s=re.sub(r'<!--start-->.*?(?=<link rel="preload")','',s,flags=re.S);s=re.sub(r'<link rel="manifest"[^>]*>','',s);s=re.sub(r'<link rel="apple-touch-icon"[^>]*>','',s);s=re.sub(r"<script type=\"module\">if\('serviceWorker'.*?</script>\n?",'',s,flags=re.S)
s=s.replace('<script type="module" src="src/game.js">',shim+'\n<script type="module" src="src/game.js">');open(A+'index.html','w').write(s)
print(sum(len(f) for _,_,f in os.walk(A)),'bestanden')
