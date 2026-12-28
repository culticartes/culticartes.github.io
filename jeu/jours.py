import asyncio,threading,http.server
from playwright.async_api import async_playwright
class Q(http.server.SimpleHTTPRequestHandler):
    def __init__(s,*a,**k): super().__init__(*a,directory='dist',**k)
    def log_message(s,*a): pass
srv=http.server.ThreadingHTTPServer(('127.0.0.1',8171),Q);threading.Thread(target=srv.serve_forever,daemon=True).start()
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']);r=[]
    for full in(0,1):
        c=await b.new_context();g=await c.new_page();er=[];g.on('pageerror',lambda e:er.append(str(e)[:200]))
        if full: await c.add_init_script("if(!localStorage['wikidex-v1'])localStorage['wikidex-v1']=JSON.stringify({complet:1})")
        await g.goto('http://127.0.0.1:8171/');await g.wait_for_selector('#gOk')
        r.append(await g.evaluate("(()=>{const o=[];for(let d=1;d<460;d++){const i=dailyIds(d);if(new Set(i).size!==3||i.some(x=>!BYID[x]))throw d;o.push(i.join())}return o})()"))
        print(await g.evaluate("[DATA.length,(()=>{let n=0;for(let d=59;d<460;d++)if(dailyIds(d).some(i=>RETIRED.has(i)))n++;return n})()]"),er)
        # demain, apres-demain, dans 40 jours : accueil et une manche
        for j in(1,2,40):
            await g.evaluate(f"(()=>{{const t=Date.now()+{j}*864e5,D=Date;window.Date=class extends D{{constructor(...a){{a.length?super(...a):super(t)}}static now(){{return t}}}};document.querySelectorAll('.gate').forEach(m=>m.remove());S.consent={{v:LEGAL_V}};closeStage();setTab('home');startDaily()}})()")
            await g.wait_for_selector('#guessForm');print(j,await g.evaluate('[today(),SES.ids.join()]'))
        print(er);await c.close()
    print('memes defis debut/complet',r[0]==r[1]);await b.close()
asyncio.run(main())
