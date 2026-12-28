import sys,asyncio,json,threading,http.server
from playwright.async_api import async_playwright
class Q(http.server.SimpleHTTPRequestHandler):
    def __init__(s,*a,**k): super().__init__(*a,directory='../site',**k)
    def log_message(s,*a): pass
srv=http.server.ThreadingHTTPServer(('127.0.0.1',8132),Q);threading.Thread(target=srv.serve_forever,daemon=True).start()
IDS=sys.argv[1:]
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']);g=await b.new_page(viewport={'width':600,'height':800},device_scale_factor=2)
    await g.goto('http://127.0.0.1:8132/');await g.wait_for_selector('#gOk',timeout=60000)
    print(await g.evaluate("IDS=>IDS.map(i=>[i,BYID[i].name,BYID[i].rar,BYID[i].cred.slice(-30),JSON.stringify(BYID[i].img)].join(' / ')).join('\\n')",IDS))
    await g.evaluate("document.querySelector('.gate').remove();document.body.innerHTML='<div id=X style=\"width:300px;margin:20px\"></div>';document.body.style.background='transparent';document.documentElement.style.background='transparent'")
    for i in IDS:
        await g.evaluate("i=>{X.innerHTML=cardFace(BYID[i],{big:true,own:true});X.firstElementChild.style.width='300px'}",i);await g.wait_for_timeout(350)
        await g.locator('#X > *').first.screenshot(path=f'c/{i}.png',omit_background=True,animations='disabled')
    await b.close()
asyncio.run(main())
