from PIL import Image,ImageFilter
import base64,io,json
A={}
def e(n,im,q=88):
    b=io.BytesIO();im.save(b,'WEBP',quality=q,method=6);A[n]='data:image/webp;base64,'+base64.b64encode(b.getvalue()).decode();return len(b.getvalue())//1024
def rand(im,px,kl):
    a=im.split()[3];d=a.filter(ImageFilter.MaxFilter(px*2+1)).filter(ImageFilter.GaussianBlur(.8));o=Image.new('RGBA',im.size,kl+(0,));o.putalpha(d);o.alpha_composite(im);return o
from PIL import ImageEnhance
def pop(im,s_,c_):
    a=im.split()[3];q=ImageEnhance.Contrast(ImageEnhance.Color(im.convert('RGB')).enhance(s_)).enhance(c_).convert('RGBA');q.putalpha(a);return q
t=0
for n in('pauze','speel','opnieuw','kaart','huis','volgende','muziek','muziek0','geluid','geluid0','hendel','spuit','rail','meter','start','paneel','tegel','tegel0','trekker','schoon','pauzetekst','bo_blij','bo_slaap','logo'):t+=e(n,pop(Image.open(f'ui2/{n}.png'),1.55 if n[:2]=='bo' else 1.16,1.08 if n[:2]=='bo' else 1.03))
S=184;g=Image.new('RGBA',(S*12,S))
for k in range(12):
    i=Image.open('ui2/gem%02d.png'%k).resize((S-16,S-16),Image.LANCZOS);b=Image.new('RGBA',(S,S));b.paste(i,(8,12));b=rand(b,6,(10,28,84));g.paste(b,(k*S,0))
    if k==0:
        a=b.split()[3];h=Image.new('RGBA',(S,S),(10,40,110,0));h.putalpha(a.point(lambda v:int(v*.55)));t+=e('kas',h)
t+=e('gem',g);json.dump(A,open('ui2/ui.json','w'));print(t,'KB')
