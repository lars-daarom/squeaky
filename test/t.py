import sys,asyncio
from playwright.async_api import async_playwright
# gebruik: t.py script.js prefix [breedte hoogte dpr]
js=open(sys.argv[1]).read();w,h,d=(float(x) for x in (sys.argv[3:6] or (390,780,1.5)))
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
        c=await b.new_context(viewport={'width':int(w),'height':int(h)},device_scale_factor=d,service_workers='block')
        pg=await c.new_page();pg.on('console',lambda m:None if 'GPU stall' in m.text or 'not valid' in m.text else print('C',m.type,m.text[:900]));pg.on('pageerror',lambda e:print('ERR',e))
        await pg.goto('http://localhost:8123/index.html#test');await pg.wait_for_function('window.__bo||/could not/.test(document.body.innerText)',timeout=90000)
        await pg.evaluate("__bo.stop();window.adv=(s)=>{for(let i=0;i<Math.round(s*60);i++)__bo.advance(1/60)}")
        for i,l in enumerate([x for x in js.split('\n---\n') if x.strip()]):
            r=await pg.evaluate('async()=>{const b=__bo;'+l+'\n;b.draw();return window.__r}');print(i,r,flush=True)
            await pg.wait_for_timeout(1500);await pg.screenshot(path=f'{sys.argv[2]}{i}.png',timeout=120000)
        await b.close()
asyncio.run(main())
