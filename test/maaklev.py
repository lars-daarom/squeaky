import sys
a=[int(x) for x in sys.argv[1].split(',')]
s=open('bot.js').read()+"\n;window.kort=async(n,T)=>{b.snel=1;const o=b.advance;let k=0;const st=b.G;await b.begin(n);b.zetDag(b.LEVELS[n].dag);}\n;window.__r='ok'"
for n in a:
    s+=f"\n---\nb.snel=1;{{const A=window.adv;let c=0;window.adv=s=>{{if(b.G.mode==='speel'&&b.G.tijd>{4.2 if n%10 not in(3,8) else 7}){{b.G.stil=1;return}}A(s)}};const p=bot({n});await p;window.adv=A}}b.snel=0;adv(.35);window.__r=b.G.mode+' '+b.G.tijd.toFixed(1)"
open('lev.js','w').write(s)
