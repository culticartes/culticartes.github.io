import asyncio,threading,http.server,time,sys
from playwright.async_api import async_playwright
class Q(http.server.SimpleHTTPRequestHandler):
    def __init__(s,*a,**k): super().__init__(*a,directory='dist',**k)
    def log_message(s,*a): pass
srv=http.server.ThreadingHTTPServer(('127.0.0.1',8161),Q);threading.Thread(target=srv.serve_forever,daemon=True).start()
U='http://127.0.0.1:8161/'
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    cx=await b.new_context(viewport={'width':390,'height':844},device_scale_factor=1.3,has_touch=True,is_mobile=True,accept_downloads=True);g=await cx.new_page();er=[]
    g.on('pageerror',lambda e:er.append(str(e)[:300]));reqs=[];g.on('request',lambda r:reqs.append(r.url))
    n=[0]
    async def shot(t):
        await g.screenshot(path=f'/tmp/s{n[0]}.png');print(n[0],t);n[0]+=1
    day=await g.evaluate("1") 
    await g.goto(U+'#j58-11-135',wait_until='commit')
    t=time.time();await g.wait_for_selector('#gOk',timeout=60000);print('accueil',round(time.time()-t,1),'encyclo?',any('encyclo' in r for r in reqs))
    print('jour',await g.evaluate('today()'),'cartes',await g.evaluate('DATA.length'))
    await g.wait_for_timeout(400);await shot('porte')
    await g.click('#gOk');await g.wait_for_selector('#guessForm',timeout=15000);await g.wait_for_timeout(500);await shot('manche')
    # absence courte puis rechargement
    async def answer():
        nm=await g.evaluate('SES.round.d.name');await g.fill('#guessInput',nm);await g.press('#guessInput','Enter');await g.wait_for_selector('.result')
    await answer();await g.wait_for_timeout(900);await g.click('#next')
    await g.wait_for_selector('#guessForm');await g.click('#quit');await g.wait_for_selector('#playDaily');await g.wait_for_timeout(300);await shot('accueil en cours')
    await g.click('#playDaily');print('reprise rev',await g.evaluate('SES.round.rev'),await g.evaluate("document.querySelector('#fb').textContent"))
    await answer();await g.click('#next');await answer();await g.click('#next');await g.wait_for_selector('#share');await g.wait_for_timeout(500)
    await g.screenshot(path='/tmp/fin.png',full_page=False);await g.evaluate("stage.scrollTop=9999");await shot('fin bas')
    print(await g.evaluate('dailyShareText(today())'))
    async with g.expect_download() as d: await g.click('#rapOk')
    print(open(await (await d.value).path()).read()[:420])
    await g.wait_for_timeout(1500);print('encyclo apres',sum('encyclo' in r for r in reqs))
    await g.click('#suiv30');await g.wait_for_selector('#guessForm');print(await g.evaluate('sesTitle()'))
    for i in range(3):
        await answer();await g.click('#next')
    await g.wait_for_selector('#suiv30');await g.wait_for_timeout(300);await shot('fin archive')
    await g.click('#done');await g.wait_for_selector('#arch30');await g.evaluate("document.querySelector('#arch30').scrollIntoView()");await g.wait_for_timeout(300);await shot('accueil archive')
    print('qualite',await g.evaluate("(()=>{let a=0;for(let i=0;i<300;i++)if(/^Wd/.test(pickFree('all')))a++;return a/300})()"))
    for tab in('album','market','packs','profile'):
        await g.evaluate(f"setTab('{tab}')");await g.wait_for_timeout(300)
    await g.reload(wait_until='commit');await g.wait_for_selector('#shareDaily',timeout=60000);print('2e visite cartes',await g.evaluate('DATA.length'),await g.evaluate('[nCards(),Object.keys(S.cards).map(i=>i+BYID[i].name+owned(BYID[i])+RETIRED.has(i))]'))
    print('qualite complete',await g.evaluate("""(()=>{const o={};let a=0;for(let i=0;i<300;i++)if(/^Wd/.test(pickFree(false)))a++;o.libre=a/300;for(const t of['bronze','argent','or']){let n=0,k=0;for(let i=0;i<150;i++)for(const c of drawCards(t)){n++;if(c.d.enc)k++}o[t]=k/n}return o})()"""))
    for tab in('home','album','market','packs','profile'):
        await g.evaluate(f"setTab('{tab}')");await g.wait_for_timeout(200);print('largeur',tab,await g.evaluate('[document.documentElement.scrollWidth,innerWidth]'))
    print('confort',await g.evaluate("!!document.querySelector('#view [data-son]')"))
    print('ERR',er)
    # duel recu, nouveau joueur
    c2=await b.new_context(viewport={'width':390,'height':844},has_touch=True,is_mobile=True);h=await c2.new_page();h.on('pageerror',lambda e:er.append(str(e)[:200]))
    await h.goto(U+'#defi-40000123-17-32041');await h.wait_for_selector('#gOk');print(await h.inner_text('#gT'));await h.click('#gOk');await h.wait_for_selector('#guessForm');print(await h.evaluate('sesTitle()'))
    print('ERR',er);await b.close()
asyncio.run(main())
