# schrijft src/levels.js: alle 80 levels plus de sfeer per wereld. Verbruik komt van de testspeler.
import sys,json,os,re;sys.path.insert(0,'/home/claude/squeaky/blender')
import werelden as W
oud=open('/home/claude/squeaky/blender/wereld1.js').read()
vb=json.load(open('/home/claude/squeaky/blender/verbruik.json')) if os.path.exists('/home/claude/squeaky/blender/verbruik.json') else {}
import subprocess
w1=json.loads(subprocess.run(['node','-e',oud.replace('export const LEVELS=','const LEVELS=').split('// hoeden')[0]+';console.log(JSON.stringify(LEVELS))'],capture_output=True,text=True).stdout)
for n,l in enumerate(w1):
    I=W.IND[l.pop('ind')];l['ramen']=[list(r) for r in I['r']];l['top']=I['top'];vr,_=W.puzzel(l,n,'ABCDEFGHEG'[n])
    if 'zeep' in l:l['zeep']=[vr[0]]
alles=[]
for w in range(8):
    L=w1 if w==0 else [c['spel'] for c in W.maak(w)]
    for n,l in enumerate(L):
        l=dict(l);i=w*10+n;v=vb.get(str(i))
        # speling: hoeveel water een goede speler overhoudt. Per wereld loopt het op van ruim naar krap.
        a,b=1.55-.022*w,1.22-.013*w;ruim=a+(b-a)*(n/9)
        if n==4:ruim+=.10
        if n==0:ruim+=.10
        if v:l['cap']=round(v*ruim/(.667+.22*len(l.get('ton',[]))+.30*max(0,len(l.get('fases',[]))-1)),2)
        l.setdefault('cap',3);l['w']=w;l['n']=n;alles.append(l)
SFEER=[
 dict(naam='Little Town',dief='duif',vuil=[[.24,.15,.06],[.46,.33,.16]],pad=[[.40,.34,.50],[.60,.52,.66],[.80,.50,.52]],gras=[[.10,.42,.05],[.26,.68,.08],[.58,.90,.14],1],lied=[[262,330,392,523],[220,262,330,440],[175,262,349,440],[196,247,392,494]],tempo=.215,klank='triangle'),
 dict(naam='Sunny Harbor',dief='meeuw',vuil=[[.50,.48,.40],[.86,.84,.74]],pad=[[.52,.32,.15],[.70,.45,.22],[.82,.56,.30]],gras=[[.30,.52,.10],[.56,.74,.16],[.84,.92,.36],.10],lucht=[[.02,.34,.92,.4],[.40,.86,1.0,.75]],lied=[[294,370,440,587],[247,294,370,494],[196,294,392,494],[220,277,440,554]],tempo=.20,klank='triangle'),
 dict(naam='Frosty Peaks',dief='pinguin',vuil=[[.20,.24,.34],[.46,.52,.62]],pad=[[.50,.58,.76],[.68,.78,.94],[.60,.70,.92]],gras=[[.6,.75,.95],[.8,.9,1],[.95,.98,1],.0],lucht=[[.06,.30,.82,.4],[.62,.84,1.0,.7]],zon=[.92,.98,1.12],sneeuw=1,lied=[[330,415,494,659],[277,330,415,554],[220,330,440,554],[247,311,494,622]],tempo=.25,klank='sine'),
 dict(naam='Candy Carnival',dief='meeuw',vuil=[[.42,.10,.20],[.78,.34,.42]],pad=[[.92,.52,.66],[.98,.74,.80],[1.0,.84,.46]],gras=[[.12,.52,.38],[.36,.80,.58],[.72,.98,.82],.6],lucht=[[.42,.40,1.0,.45],[1.0,.62,.86,.5]],lied=[[349,440,523,698],[294,349,440,587],[233,349,466,587],[262,330,523,659]],tempo=.165,klank='square'),
 dict(naam='Dune Town',dief='aap',vuil=[[.52,.30,.09],[.84,.58,.24]],pad=[[.66,.42,.22],[.84,.58,.34],[.90,.48,.30]],gras=[[.36,.48,.12],[.62,.70,.20],[.86,.86,.36],.07],lucht=[[.06,.38,.86,.3],[1.0,.74,.44,.55]],lied=[[294,311,370,440],[294,349,440,466],[262,311,392,466],[277,330,440,494]],tempo=.20,klank='triangle'),
 dict(naam='Jungle Canopy',dief='aap',vuil=[[.10,.20,.04],[.30,.42,.10]],pad=[[.34,.22,.12],[.50,.34,.18],[.36,.46,.20]],gras=[[.03,.30,.04],[.12,.52,.06],[.46,.84,.10],1.15],lucht=[[.02,.42,.66,.5],[.50,.92,.70,.5]],lied=[[220,262,330,392],[196,262,294,392],[175,220,330,349],[196,247,294,440]],tempo=.18,klank='triangle'),
 dict(naam='Neon City',dief='drone',vuil=[[.10,.07,.14],[.26,.20,.32]],pad=[[.10,.09,.24],[.17,.15,.36],[.10,.42,.62]],gras=[[0,0,0],[0,0,0],[0,0,0],0],nacht=1,lied=[[220,330,392,494],[175,262,349,440],[196,294,392,466],[165,247,330,392]],tempo=.17,klank='sawtooth'),
 dict(naam='Moon Base',dief='drone',vuil=[[.22,.20,.32],[.46,.43,.58]],pad=[[.42,.42,.58],[.58,.58,.76],[.34,.70,.86]],gras=[[0,0,0],[0,0,0],[0,0,0],0],ruimte=1,g=2.4,lied=[[262,392,494,587],[247,330,494,659],[220,330,440,523],[233,349,440,587]],tempo=.28,klank='sine')]
HOEDEN=[('emmer','Bucket',0),('h_feest','Party cone',4),('h_boot','Paper boat',12),('h_matroos','Sailor cap',22),('h_pot','Flowerpot',34),('h_muts','Bobble hat',48),('h_fez','Fez',64),('h_blad','Leaf crown',84),('h_koptel','Headphones',106),('h_antenne','Antennas',130),('h_kroon','Crown',180),('h_eend','Golden duck',-40)]
j=lambda x:json.dumps(x,separators=(',',':'))
open('/home/claude/squeaky/src/levels.js','w').write('// Gemaakt door blender/maaklevels.py. 8 werelden van 10 levels.\n// ramen: [x, hoogte, schaal]. cap: hoeveel water er in Bo past.\nexport const WERELDEN=[\n'+',\n'.join(j(s) for s in SFEER)+'];\nexport const LEVELS=[\n'+',\n'.join(j(l) for l in alles)+'];\n// hoeden: verdiend met spelen, nooit te koop. g = diamanten, e = badeenden\nexport const HOEDEN='+j([dict(k=k,naam=n,**({'g':g} if g>=0 else {'e':-g})) for k,n,g in HOEDEN])+';\n')
