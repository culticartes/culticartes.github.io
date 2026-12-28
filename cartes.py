import asyncio,json,threading,http.server
from playwright.async_api import async_playwright
class Q(http.server.SimpleHTTPRequestHandler):
    def __init__(s,*a,**k): super().__init__(*a,directory='../site',**k)
    def log_message(s,*a): pass
srv=http.server.ThreadingHTTPServer(('127.0.0.1',8131),Q);threading.Thread(target=srv.serve_forever,daemon=True).start()
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']);g=await b.new_page()
    await g.goto('http://127.0.0.1:8131/');await g.wait_for_selector('#gOk',timeout=60000)
    json.dump(await g.evaluate("DATA.map(d=>({id:d.id,cat:d.cat,name:d.name,r:d.rar,img:d.img,cred:d.cred,clues:d.clues,fact:d.fact}))"),open('cards.json','w'),ensure_ascii=False)
    await b.close()
asyncio.run(main())
