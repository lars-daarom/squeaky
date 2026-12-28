# Werelden 2 t/m 8: indelingen, levels en stijlen. Codes per level:
# L rolluik+rad, U luifel, Z zeep, D kruimeldief (duif/aap/drone), S slak, W waslijn, P slinger, B ballon, K klapluik op tijd, I ijs, N zandvlaag, T waterton, V wind, O poort. Cijfer = raam.
from levels import LV as W1
V=dict
IND=V(
 A=V(r=[(4.55,3.3,1.12),(7.85,3.3,1.12)],top=5.15,mid=[(6.2,4.2)]),
 B=V(r=[(4.55,5.25,1),(7.85,5.25,1),(4.55,3.15,1),(7.85,3.15,1)],top=6.65,mid=[(6.2,4.5),(6.2,5.9)]),
 C=V(r=[(4.55,5.75,1),(7.85,5.75,1),(4.55,3.1,1.1),(7.85,3.1,1.1)],top=7.15,mid=[(6.2,4.6),(6.2,6.2)]),
 D=V(r=[(4.55,7.2,1),(4.55,5.15,1),(4.55,3.1,1),(7.85,6.45,1),(7.85,3.5,1.12)],top=8.55,mid=[(6.2,4.85),(6.2,6.9),(6.2,3.3)]),
 E=V(r=[(4.55,7.35,1),(7.85,7.35,1),(4.55,5.25,1),(7.85,5.25,1),(4.55,3.15,1),(7.85,3.15,1)],top=8.75,mid=[(6.2,6.3),(6.2,4.3),(6.2,8.0)]),
 F=V(r=[(4.55,7.2,1),(7.85,6.35,1.1),(4.55,5.0,1),(7.85,3.75,1.1),(4.55,2.95,1)],top=8.65,mid=[(6.2,5.4),(6.2,7.4),(6.2,3.6)]),
 G=V(r=[(4.55,6.5,1.06),(7.85,6.5,1.06),(4.55,3.5,1.06),(7.85,3.5,1.06)],top=8.1,mid=[(6.2,5.0),(6.2,6.9),(6.2,3.4)]),
 H=V(r=[(4.55,7.15,1),(7.85,7.15,1),(4.55,4.3,1.18),(7.85,4.3,1.18)],top=8.6,mid=[(6.2,5.8),(6.2,3.9),(6.2,7.8)]),
 I=V(r=[(6.2,6.2,1.25),(4.2,3.2,1),(8.2,3.2,1)],top=7.75,mid=[(4.15,5.7),(8.25,5.7)]),
 J=V(r=[(3.95,6.35,.9),(6.2,6.35,.9),(8.45,6.35,.9),(3.95,4.15,.9),(6.2,4.15,.9),(8.45,4.15,.9)],top=7.65,mid=[]),
 K=V(r=[(3.95,7.3,.88),(6.2,7.3,.88),(8.45,7.3,.88),(3.95,5.3,.88),(6.2,5.0,.88),(8.45,5.3,.88),(3.95,3.3,.88),(8.45,3.3,.88)],top=8.7,mid=[]),
 L=V(r=[(6.2,4.95,2.1)],top=7.5,mid=[]),
 M=V(r=[(4.6,6.5,1.3),(7.95,6.8,1),(4.6,3.3,1.1),(7.95,3.9,1.3)],top=8.3,mid=[(6.27,5.1),(6.27,7.5),(6.27,3.5)]))
WR=[None,
 V(naam='Sunny Harbor',dief='meeuw',levels=[
  ('Swing low','A','P0'),('Ropes and buoys','B','P0P3'),('Sea breeze','G','V3.4P1'),('Rusty taps','C','T0U2U3'),('Foam party','E','Z0'),('Gull squad','F','D0D3P1'),('Deck wash','M','P0T0D1'),('Captain\'s cabin','D','L1L3P4'),('Storm warning','H','V4.6P0P3D1'),('The lighthouse inn','E','L3P0P4T1D1V2')]),
 V(naam='Frosty Peaks',dief='pinguin',levels=[
  ('Break the ice','A','I0'),('Cold snap','C','I0I3'),('Snowed in','D','I1I3V2.6'),('Swinging lanterns','H','P0P3I2'),('Warm bubbles','E','Z0I2I3'),('Penguin parade','F','D0D3I1'),('Laundry on ice','G','W0W2I2'),('Frozen wheel','D','L1L3I0I4'),('Blizzard','B','V5I0I1I3'),('Summit lodge','E','L2I1I4P3D0V2.4')]),
 V(naam='Candy Carnival',dief='meeuw',levels=[
  ('Pop!','A','B0B1'),('Balloon parade','B','B0B1B3'),('The big one','L','B0B0B0'),('Now you see it','C','K0K3'),('Sugar foam','E','Z0B2B5'),('Peekaboo','F','K1K2B4'),('Ferris swing','H','P0P1K2'),('Popcorn thieves','M','D0D3B1K2'),('Three ring circus','J','B0K1P2K3B5'),('The grand big top','E','K0K3B1B4P5Z0')]),
 V(naam='Dune Town',dief='aap',levels=[
  ('Dust devil','A','N1'),('Dry season','C','T0N1'),('Oasis','I','T0N1P0'),('Market day','B','U2U3N1D0'),('Mirage','E','Z0N1K2'),('Caravan stop','G','W0N1T0'),('Sandblast','H','V4.4N1'),('Clockwork bazaar','D','L1L3N1K4'),('The long thirst','K','N1B1K4'),('Sultan\'s palace','E','L2N1T1K1P4D0V2')]),
 V(naam='Jungle Canopy',dief='aap',levels=[
  ('Snail trail','A','S0'),('Slow and slimy','B','S0S3'),('Monkey business','G','D0D1S2'),('Vine swing','F','P0P3S2'),('Leaf bath','E','Z0S1S4'),('Rain drums','D','L1L3S0'),('Hanging garden','M','P0P3S1T0'),('Temple steps','I','D0S1S2B0'),('Hungry canopy','J','S0S2P4D1S5'),('Treetop temple','E','L3S0S5P2D1Z0V2')]),
 V(naam='Neon City',dief='drone',levels=[
  ('Open late','A','K0K1'),('Rush hour','B','K0K1K2K3'),('Drone zone','G','D0D3K1'),('Skyline wind','H','V5K2K3'),('Bubble tea','E','Z0K2K3'),('Penthouse','L','D0P0'),('Night market','C','U2U3K0D1S1'),('Power cut','D','L1L3K0D4'),('Downtown','K','K0K2K4K6D1'),('Tower of lights','E','L2K1K4P3D0T1V2.6')]),
 V(naam='Moon Base',dief='drone',levels=[
  ('Low gravity','A','T0'),('Through the hoop','B','O0'),('Moon dust','G','N1O3'),('Orbit','H','P0P1O2'),('Zero G foam','E','Z0O4'),('Airlock','C','K0K1O3'),('Robot rush','F','D0D3K1I2'),('Meteor shower','M','B0B1O3N1'),('Dark side','D','L1L3O4I0D2'),('Mission complete','E','L2O5K1I3P4D0T1')])]
# kleur per wereld: lucht, vuil, pad, gras, materiaal
PAL=[None,
 V(steen=(.96,.80,.58),steen2=(1,.88,.68),stoep=(.80,.52,.28),gras=(.98,.80,.46),heuvel1=(.95,.76,.44),heuvel2=(.30,.70,.72),blad=(.06,.62,.32),blad2=(.34,.80,.20),blad3=(.70,.92,.22)),
 V(steen=(.62,.72,.92),steen2=(.80,.88,1),stoep=(.86,.92,1),gras=(.90,.96,1),heuvel1=(.62,.78,.98),heuvel2=(.46,.62,.90),blad=(.04,.42,.36),blad2=(.10,.58,.46),blad3=(.94,.98,1),hout=(.46,.22,.10)),
 V(steen=(.98,.62,.78),steen2=(1,.80,.88),stoep=(1,.88,.60),gras=(.46,.86,.66),heuvel1=(.98,.66,.82),heuvel2=(.70,.62,.98),blad=(1,.36,.60),blad2=(1,.62,.76),blad3=(1,.86,.92)),
 V(steen=(.92,.60,.34),steen2=(.98,.72,.46),stoep=(.94,.70,.42),gras=(.98,.70,.34),heuvel1=(.96,.58,.26),heuvel2=(.98,.74,.46),blad=(.12,.56,.26),blad2=(.34,.72,.24),blad3=(.70,.86,.30)),
 V(steen=(.46,.56,.46),steen2=(.58,.68,.52),stoep=(.62,.42,.22),gras=(.16,.56,.14),heuvel1=(.06,.52,.26),heuvel2=(.10,.62,.44),blad=(.02,.46,.18),blad2=(.18,.70,.12),blad3=(.62,.92,.10)),
 V(steen=(.20,.20,.42),steen2=(.28,.26,.54),stoep=(.34,.32,.58),gras=(.14,.14,.32),heuvel1=(.16,.14,.40),heuvel2=(.22,.18,.52),blad=(.04,.60,.56),blad2=(.10,.84,.66),blad3=(.90,.30,.90),wit=(.80,.82,.96),kozijn=(.90,.92,1)),
 V(steen=(.52,.50,.66),steen2=(.64,.62,.78),stoep=(.74,.74,.90),gras=(.60,.56,.74),heuvel1=(.52,.46,.70),heuvel2=(.42,.36,.62),blad=(.30,.90,.80),blad2=(.60,.98,.90),blad3=(.98,.60,.90),wit=(.94,.96,1),kozijn=(.96,.97,1))]
MUUR=[None,
 [(1,.62,.30),(.20,.68,.92),(1,.86,.56),(.96,.44,.40),(.30,.80,.72),(.98,.98,.94),(.36,.52,.90),(1,.74,.20),(.56,.82,.96),(.96,.94,.90)],
 [(.66,.34,.18),(.36,.60,.90),(.82,.48,.24),(.90,.32,.28),(.40,.74,.84),(.58,.44,.84),(.74,.40,.20),(.22,.50,.72),(.92,.72,.40),(.80,.42,.22)],
 [(1,.56,.72),(.44,.84,.96),(1,.82,.36),(.70,.56,.98),(.50,.92,.76),(1,.66,.44),(.98,.46,.62),(.56,.70,1),(1,.88,.60),(.98,.40,.52)],
 [(.96,.66,.38),(.98,.82,.58),(.90,.50,.30),(.34,.74,.80),(1,.76,.42),(.98,.88,.70),(.94,.56,.44),(.88,.62,.34),(.99,.78,.52),(1,.86,.56)],
 [(.78,.56,.26),(.62,.76,.30),(.86,.64,.32),(.44,.66,.42),(.92,.74,.36),(.70,.46,.24),(.56,.78,.56),(.62,.62,.50),(.80,.60,.30),(.66,.70,.56)],
 [(.34,.18,.62),(.14,.34,.66),(.52,.16,.52),(.12,.42,.52),(.26,.22,.70),(.18,.16,.42),(.58,.22,.40),(.16,.28,.58),(.38,.20,.66),(.20,.18,.56)],
 [(.86,.88,.98),(.62,.72,.96),(.96,.84,.62),(.72,.66,.94),(.62,.88,.90),(.94,.72,.72),(.80,.84,.94),(.60,.64,.86),(.70,.80,.98),(.94,.92,1)]]
DAK=[None,['schuin','trap','mansard','pannen','plat'],['a','a','sneeuwdak','a'],['tent','mansard','tent','trap'],['koepel','plat','koepel','kasteel'],['blad','blad','kasteel','blad'],['neon','plat','neon'],['capsule','capsule','neon']]
STIJL=[None,'planken','vakwerk','snoep','adobe','bamboe','neonwand','metaal']
HOOFD=[None,['matroos','duikbril','zon','strohoed'],['muts','oorwarm','sjaal','muts2'],['clown','feest','suiker','hoedje'],['tulband','zon','fez','sluier'],['bladkroon','bloem','veer','tropen'],['koptel','kam','vizier','pet'],['helm','antenne','vizier','ster3']]
NAAM=[None,'Finn Coral Skip Sandy Bubbles Marina Hook Pearl Gale Captain'.split(),'Yuki Frost Olaf Heidi Nils Pingu Wool Rime Blizz Alpina'.split(),'Poppy Lolly Jumbo Boo Fluffy Giggles Twirl Kernel Trio Ringo'.split(),'Dusty Sahra Olive Zaid Shimmer Camila Gust Tock Thirza Sultan'.split(),'Shelly Goo Koko Tarzo Moss Drum Fern Ozo Leafy Tiki'.split(),'Neo Dash Bolt Sky Boba Lux Miso Watt Metro Nova'.split(),'Luno Hoop Crater Orbi Foamo Vent Beep Comet Umbra Stella'.split()]
import colorsys,re
def maak(w):
    if w==0:return W1
    uit=[];P=PAL[w]
    for n,(naam,ind,code) in enumerate(WR[w]['levels']):
        L=IND[ind];q=w*17+n*7;hue=(n*.382+w*.13)%1;mint=colorsys.hls_to_rgb(hue,.56,.86);lt=colorsys.hls_to_rgb(hue,.90,.8);jap=colorsys.hls_to_rgb((hue+.42)%1,.50,.86);lid=colorsys.hls_to_rgb(hue,.30,.8)
        mu=MUUR[w][n];d=colorsys.hls_to_rgb((colorsys.rgb_to_hls(*mu)[0]+.5)%1,.48,.86);bk=tuple(c*.80 for c in mu)
        dk={1:[(.96,.24,.16),(.10,.34,.72),(.98,.60,.10)],2:[(.94,.97,1)]*3,3:[(.98,.28,.46),(.42,.34,.94),(1,.70,.12)],4:[(.10,.56,.62),(.98,.80,.24),(.20,.42,.74)],5:[(.20,.66,.14),(.36,.52,.16),(.12,.52,.26)],6:[(.10,.90,.96),(1,.24,.74),(.98,.84,.12)],7:[(.40,.86,.98),(.98,.56,.30),(.72,.52,1)]}[w][n%3]
        c=V(ramen=L['r'],top=L['top'],dak=DAK[w][n%len(DAK[w])],rijen=3+n%2,kl=V(muur=mu,dak=dk,dak2=tuple(x*.82 for x in dk),deur=d,baksteen=bk,behang1=colorsys.hls_to_rgb((hue+.1)%1,.66,.7),behang2=colorsys.hls_to_rgb((hue+.45)%1,.62,.75),behang3=colorsys.hls_to_rgb((hue+.75)%1,.66,.7),**P),
          deco=[],stijl=STIJL[w],wereld=w,bew=V(oor=['rond','lang','punt','hoorn','spriet'][(n*3+w)%5],mint=mint,mint2=lt,japon=jap,hoofd=HOOFD[w][n%4]))
        lv=V(naam=naam,ramen=[list(r) for r in L['r']],top=L['top'],bewoner=NAAM[w][n],lid=[round(x*.7,3) for x in lid],dag=[.03,.12,.24,.36,.16,.06,.28,.44,.62,.30][n]);mid=list(L['mid'])
        if w==6:lv['dag']=[.70,.76,.80,.62,.74,.72,.78,.70,.76,.74][n]
        for k,a in re.findall(r'([A-Z])([\d.]*)',code):
            i=int(a) if a.isdigit() else 0;r=L['r'][min(i,len(L['r'])-1)];y=r[1]
            if k=='L':
                lv.setdefault('luik',[]).append(i);c['luik']=lv['luik']
                if 'rad' not in lv:lv['rad']=list(mid.pop(0));c['rad']=tuple(lv['rad']);c['deco']+=['rolkast']
            if k=='U':lv.setdefault('luifel',[]).append([r[0],round(y+.68*r[2]+.31,2)]);c['luifel']=[tuple(v) for v in lv['luifel']];c['deco']=list(set(c['deco']+['luifels']))
            if k=='Z':lv.setdefault('zeep',[]).append(list(mid.pop(0)))
            if k=='T':lv.setdefault('ton',[]).append(list(mid.pop(0)))
            if k=='D':lv.setdefault('duif',[]).append(i)
            if k=='S':lv.setdefault('slak',[]).append(i)
            if k=='W':h=round(y+.68*r[2]+.20,2);lv.setdefault('was',[]).append([h,['trui','sok'] if i<2 else ['broek','trui']]);c.setdefault('lijn',[]).append(h)
            if k=='P':lv.setdefault('slinger',[]).append([r[0],round(y+1.35*r[2]**.5,2),round(1.30*r[2]**.5,2),round(.75+.05*n,2)])
            if k=='B':m=sum(1 for b in lv.get('ballon',[]) if b[2]==i);lv.setdefault('ballon',[]).append([round(r[0]+[0,-.95,.95][m%3],2),round(y+[0,.35,-.3][m%3],2),i])
            if k=='K':lv.setdefault('klap',[]).append(i)
            if k=='I':lv.setdefault('ijs',[]).append(i)
            if k=='N':lv['zand']=1
            if k=='V':lv['wind']=float(a)
            if k=='O':lv['poort']=[*mid.pop(0),i]
        # badeend verstoppen op een vrije plek
        top=L['top'];lv['eend']=[[6.2,2.38,-1.28],[8.9,top+.28,-1.36],[3.3,top+.28,-1.36],[L['r'][-1][0]+.62*L['r'][-1][2],round(L['r'][-1][1]-.68*L['r'][-1][2]-.13,2),-1.36],[6.2,top+.28,-1.36]][(n*2+w)%5]
        c['spel']=lv;uit.append(c)
    return uit
DATA=[V(naam='Little Town',dief='duif')]+[V(naam=x['naam'],dief=x['dief']) for x in WR[1:]]
