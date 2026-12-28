# zet de losse renders om naar webp met stickerrand
from PIL import Image,ImageFilter,ImageEnhance
import glob,os
def rand(im,px,k):
    a=im.split()[3];d=a.filter(ImageFilter.MaxFilter(px*2+1)).filter(ImageFilter.GaussianBlur(.8));o=Image.new('RGBA',im.size,k+(0,));o.putalpha(d);o.alpha_composite(im);return o
for f in glob.glob('ui/hoed_*.png')+['ui/eend.png']:
    i=Image.open(f).convert('RGBA').resize((220,220),Image.LANCZOS);b=Image.new('RGBA',(240,240));b.paste(i,(10,10));a=b.split()[3];q=ImageEnhance.Color(b.convert('RGB')).enhance(1.12).convert('RGBA');q.putalpha(a);q=rand(rand(q,3,(255,255,255)),3,(10,28,84));q.resize((200,200),Image.LANCZOS).save('../assets/ui/'+os.path.basename(f)[:-3]+'webp',quality=88,method=6)
Image.open('ui/hoed.png').save('../assets/ui/hoed.webp',quality=88,method=6)
