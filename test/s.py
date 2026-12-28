import asyncio,sys
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
        c=await b.new_context(viewport={'width':390,'height':780},has_touch=True,is_mobile=True);pg=await c.new_page();pg.on('pageerror',lambda e:print('ERR',e));pg.on('requestfailed',lambda r:print('MIS',r.url))
        pg.on('response',lambda r:print(r.status,r.url) if r.status>=400 else None)
        await pg.goto('http://localhost:8124/squeaky/');await pg.wait_for_function('window.__bo',timeout=90000)
        print(await pg.evaluate("""async()=>{const b=__bo;b.stop();b.snel=1;await b.begin(4);b.K.x=.5;for(let i=0;i<200;i++)b.advance(1/60);const h=document.querySelector('#hoog'),s=document.querySelector('#spuit'),r=h.getBoundingClientRect(),q=s.getBoundingClientRect(),k=document.querySelector('#hoog b').getBoundingClientRect();
        const ev=(e,t,id,x,y)=>e.dispatchEvent(new PointerEvent(t,{pointerId:id,clientX:x,clientY:y,bubbles:true,cancelable:true,pointerType:'touch'})),uit=[b.G.mode];ev(s,'pointerdown',11,q.left+50,q.top+50);uit.push('spuit '+b.S.squirt);const v0=b.K.Ht;ev(h,'pointerdown',12,k.left+20,k.top+8);uit.push('sprong bij vastpakken '+(b.K.Ht-v0).toFixed(3));let mx=0,l=b.K.Ht;for(let i=0;i<60;i++){ev(h,'pointermove',12,k.left+20,k.top+8-i*2);b.advance(1/60);mx=Math.max(mx,Math.abs(b.K.Ht-l));l=b.K.Ht}uit.push('grootste stap '+mx.toFixed(3),'spuit nog aan '+b.S.squirt);ev(h,'pointerup',12,0,0);const e=b.K.Ht;ev(s,'pointermove',11,q.left+80,q.top+20);uit.push('slider blijft '+(e===b.K.Ht));ev(s,'pointerup',11,0,0);uit.push('spuit uit '+!b.S.squirt);return uit.join(' | ')}"""))
        await pg.wait_for_timeout(6000);print('sw',await pg.evaluate("navigator.serviceWorker.controller?.state||(await_=0,(navigator.serviceWorker.getRegistration()).then?'registratie':'nee')"))
        await c.set_offline(True);await pg.reload();await pg.wait_for_function('window.__bo',timeout=60000);print('offline start ok')
        await b.close()
asyncio.run(main())
