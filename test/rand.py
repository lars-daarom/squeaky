import asyncio
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.webkit.launch();c=await b.new_context(viewport={'width':390,'height':700},has_touch=True,is_mobile=True);pg=await c.new_page();pg.on('pageerror',lambda e:print('ERR',e));pg.on('console',lambda m:print('C',m.text[:200]) if m.type=='error' or 'WebGL' in m.text else None)
        gem=['3']*9+['0']+['3']*9+['0']+['3']*9+['0']+['3']*9+['0']*5+['3']*9+['0']*2+['3']*8+['0']+['3']*9
        await pg.add_init_script("localStorage.squeaky2='{\"gems\":[%s]}'"%','.join(gem))
        await pg.goto('http://localhost:8123/index.html');await pg.wait_for_function('window.__bo',timeout=90000);await pg.wait_for_timeout(4000)
        z="(()=>{const s=getComputedStyle(document.documentElement);return s.getPropertyValue('--edge-top-background')+' '+s.getPropertyValue('--edge-bottom-background')+' meta '+document.querySelector('meta[name=theme-color]').content+' html '+s.backgroundColor+' body '+getComputedStyle(document.body).backgroundColor+' breed '+document.documentElement.scrollWidth})()"
        print('titel',await pg.evaluate(z));await pg.screenshot(path='R0.png')
        await pg.tap('#start');await pg.wait_for_timeout(3500);print('werelden',await pg.evaluate(z))
        await pg.evaluate("__bo.naarLevels(0)");await pg.wait_for_timeout(2500);print('levels',await pg.evaluate(z));await pg.screenshot(path='R1.png')
        for i,(n,t) in enumerate(((9,'baas1'),(29,'w3'),(63,'w7'))):
            await pg.evaluate(f"__bo.begin({n})");await pg.wait_for_timeout(9000);print(t,await pg.evaluate(z));await pg.screenshot(path=f'R{i+2}.png')
        await pg.tap('#pauze');await pg.wait_for_timeout(1500);print('pauze',await pg.evaluate(z));await pg.screenshot(path='R5.png');await b.close()
asyncio.run(main())
