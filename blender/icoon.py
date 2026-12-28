from PIL import Image,ImageFilter,ImageEnhance,ImageDraw
import numpy as np,math
S=1024;b=Image.open('ui/icoon.png').convert('RGBA').resize((S,S),Image.LANCZOS)
yy,xx=np.mgrid[0:S,0:S]/S;r=np.hypot(xx-.5,yy-.40);k=np.clip(1-r/.78,0,1)[...,None]
a=np.array([0,92,226.]);c=np.array([92,226,255.]);bg=a+(c-a)*k**.85
t=(np.degrees(np.arctan2(yy-.42,xx-.5))%30);ray=np.clip((7.5-np.abs(t-15))*2.2,0,1)[...,None]*np.clip(r*1.9-.25,0,1)[...,None];bg=bg+ray*22
im=Image.fromarray(np.clip(bg,0,255).astype(np.uint8)).convert('RGBA')
al=b.split()[3];sh=Image.new('RGBA',(S,S),(0,40,130,0));sh.putalpha(al.filter(ImageFilter.GaussianBlur(26)).point(lambda v:int(v*.55)));im.alpha_composite(sh,(0,0))
q=ImageEnhance.Contrast(ImageEnhance.Color(b.convert('RGB')).enhance(1.24)).enhance(1.06).convert('RGBA');q.putalpha(al);im.alpha_composite(q)
im=im.convert('RGB');A='../assets/';im.save('ui/icoon_af.png')
for n in(180,192,512):im.resize((n,n),Image.LANCZOS).save(A+f'icon-{n}.png',optimize=True)
m=Image.fromarray(np.clip(bg,0,255).astype(np.uint8)).convert('RGB');z=int(S*.84);k_=im.resize((z,z),Image.LANCZOS);mk=Image.new('L',(z,z),0);ImageDraw.Draw(mk).rounded_rectangle((8,8,z-8,z-1),60,fill=255);m.paste(k_,((S-z)//2,S-z),mk.filter(ImageFilter.GaussianBlur(10)));m.resize((512,512),Image.LANCZOS).save(A+'icon-maskable.png',optimize=True)
# voorbeeld: afgerond, groot en klein naast elkaar
v=Image.new('RGB',(1500,760),(236,238,242));x=40
for n in(640,240,120,60):
    i=im.resize((n,n),Image.LANCZOS);mk=Image.new('L',(n*4,n*4),0);ImageDraw.Draw(mk).rounded_rectangle((0,0,n*4-1,n*4-1),int(n*4*.2237),fill=255);v.paste(i,(x,60),mk.resize((n,n),Image.LANCZOS));x+=n+50
v.save('../test/icoon.png')
g=np.asarray(q.convert('L')).astype(float);w=np.asarray(al).astype(float);d=(np.abs(g-g[w>0].mean())*w)[:int(S*.75)];print('zwaartepunt x',(d.sum(0)*np.arange(S)).sum()/d.sum()/S)
