import asyncio,sys
from playwright.async_api import async_playwright
OP='{"gems":[%s],"eend":[1,1,0,1,1],"hoed":3,"g":true,"m":true}'
async def main():
    async with async_playwright() as p:
        b=await (p.webkit.launch() if len(sys.argv)>2 else p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']))
        for n,w,h in [x for x in(('kort',375,667),('lang',402,874),('land',844,390),('pad',820,1100)) if len(sys.argv)<2 or x[0] in sys.argv[1]]:
            c=await b.new_context(viewport={'width':w,'height':h},has_touch=True,is_mobile=True,device_scale_factor=1);pg=await c.new_page();pg.on('pageerror',lambda e:print('ERR',e));pg.on('console',lambda m:print(m.text[:200]) if m.type=='error' else None)
            await pg.add_init_script("if(!localStorage.squeaky2)localStorage.squeaky2='%s'"%(OP%','.join(['3','3','2','3','2','1'])))
            await pg.goto('http://localhost:8123/index.html');await pg.wait_for_function('window.__bo',timeout=90000)
            async def foto(k,t=1800):
                await pg.evaluate("__bo.stop();for(let i=0;i<8;i++)__bo.advance(1/60);__bo.draw()");await pg.wait_for_timeout(t);await pg.screenshot(path=f'U{n}{k}.png')
            await foto(0);await pg.tap('#hoedKnop');await pg.wait_for_timeout(2000);await foto(1,2500);await pg.tap('#terug2');await pg.wait_for_timeout(4000)
            await pg.tap('#start');await foto(2,2500);await pg.tap('.kaart');await foto(3,2500);await pg.tap('.tegel:nth-child(7)');await pg.wait_for_timeout(4500)
            print(n,await pg.evaluate("(()=>{const b=__bo;b.snel=1;for(let i=0;i<500&&b.G.mode!=='speel';i++)b.advance(1/60);const s=document.querySelector('#spuit').getBoundingClientRect();const h=document.querySelector('#hoog').getBoundingClientRect();return b.LN+' '+b.G.mode+' spuit '+[s.left,s.top,s.right,s.bottom].map(Math.round)+' slider '+[h.left,h.top,h.bottom].map(Math.round)+' breed '+document.documentElement.scrollWidth})()"))
            await foto(4);await pg.tap('#pauze');await foto(5);await pg.tap('#verder');await pg.wait_for_timeout(300)
            await pg.evaluate("(()=>{const b=__bo;b.G.mode='speel';b.op.eend[6]=1;b.G.eend=true;b.S.fatT=.52;b.G.tijd=41;b.einde();b.G.getoond=true;b.toonKlaar()})()");await foto(6,4200)
            print(await pg.evaluate("[document.querySelector('#nieuw').hidden,document.querySelector('#nieuw').innerText,JSON.parse(localStorage.squeaky2).gems.slice(0,8)+'']"));await c.close()
        await b.close()
asyncio.run(main())
