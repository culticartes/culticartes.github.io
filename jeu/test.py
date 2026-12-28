import asyncio,json,threading,http.server,shutil,os
from playwright.async_api import async_playwright
CSP="default-src 'self' 'unsafe-inline' data: blob:"
class Q(http.server.SimpleHTTPRequestHandler):
    def __init__(s,*a,**k): super().__init__(*a,directory='dist',**k)
    def end_headers(s): s.send_header('Content-Security-Policy',CSP);super().end_headers()
    def log_message(s,*a): pass
srv=http.server.ThreadingHTTPServer(('127.0.0.1',8130),Q);threading.Thread(target=srv.serve_forever,daemon=True).start()
U='http://127.0.0.1:8130/'
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    cx=await b.new_context(viewport={'width':390,'height':844},accept_downloads=True);pg=await cx.new_page()
    err=[];ext=[];bad=[]
    pg.on('pageerror',lambda e:err.append(str(e)[:200]));pg.on('console',lambda m:err.append(m.text[:200]) if m.type=='error' else None)
    pg.on('request',lambda r:ext.append(r.url) if not r.url.startswith((U,'data:','blob:')) else None);pg.on('response',lambda r:bad.append((r.status,r.url)) if r.status>=400 else None)
    await pg.goto(U,timeout=90000);await pg.wait_for_selector('#gOk',timeout=20000);await pg.wait_for_timeout(1500);await pg.screenshot(path='t1.png')
    await pg.click('#gOk')
    await pg.wait_for_selector('#guessInput',timeout=10000);await pg.wait_for_timeout(500);await pg.screenshot(path='t2.png')
    for i in range(3):
        n=await pg.evaluate('BYID[SES.ids[SES.i]]?.name||BYID[SES.round.id]?.name||SES.round.d?.name')
        await pg.fill('#guessInput',n);await pg.evaluate("document.querySelector('#guessForm').requestSubmit()");await pg.wait_for_timeout(1800)
        if i==0:await pg.screenshot(path='t3.png')
        btns=await pg.eval_on_selector_all('#stageIn .btn.primary',"l=>l.map(b=>b.textContent)");print(i,n,btns)
        await pg.locator('#stageIn .btn.primary').last.click();await pg.wait_for_timeout(900)
    await pg.screenshot(path='t4.png');print('partage',await pg.evaluate('dailyShareText(today())'))
    await pg.evaluate("closeStage();setTab('packs')");await pg.wait_for_timeout(400);await pg.evaluate("document.querySelector('[data-open]:not([disabled])').click()");await pg.wait_for_timeout(300);await pg.click('#bigPack',force=True);await pg.wait_for_timeout(1800);await pg.click('#revealAll');await pg.wait_for_timeout(2600);await pg.screenshot(path='t5.png')
    t=await pg.evaluate("closeStage(),setTab('packs'),document.body.innerText");print('achat orbes visible dans packs:','Acheter des' in t)
    await pg.evaluate("setTab('market')");await pg.wait_for_timeout(500);await pg.screenshot(path='t6.png');print('robots',(await pg.inner_text('#view')).count('robot'))
    await pg.evaluate("setTab('profile')");await pg.wait_for_timeout(500);await pg.screenshot(path='t7.png',full_page=True)
    t=await pg.inner_text('#view');print('euro',t.count('€'),'premium',t.lower().count('premium'),'claude',t.lower().count('claude'))
    for k in ['mentions','privacy','cookies','cgu','access']:
        await pg.evaluate(f"openDoc('{k}')");x=await pg.inner_text('.modal');assert '[' not in x and 'claude' not in x.lower() and 'undefined' not in x,(k,x[:300]);await pg.evaluate("document.querySelectorAll('.modal').forEach(m=>m.remove())")
    avant=await pg.evaluate("JSON.stringify([Object.keys(S.cards).sort(),S.coins])")
    async with pg.expect_download() as d: await pg.click('#dlData')
    await (await d.value).save_as('sv.json')
    await pg.click('#delData')
    async with pg.expect_navigation(timeout=60000): await pg.click('#delData')
    await pg.wait_for_selector('#gOk');print('efface',await pg.evaluate('Object.keys(S.cards).length'))
    await pg.click('#gOk');await pg.wait_for_timeout(1500);await pg.evaluate("closeStage();setTab('profile')")
    async with pg.expect_navigation(timeout=60000): await pg.set_input_files('#upData','sv.json')
    await pg.wait_for_timeout(2500);apres=await pg.evaluate("JSON.stringify([Object.keys(S.cards).sort(),S.coins])");print('restaure',avant==apres,await pg.evaluate("!!document.querySelector('#gOk')"))
    await pg.evaluate("setTab('profile')");await pg.click('#reset')
    async with pg.expect_navigation(timeout=60000): await pg.click('#reset')
    await pg.wait_for_timeout(2500);print('remise a zero',await pg.evaluate("[Object.keys(S.cards).length,!!document.querySelector('#playDaily'),!!document.querySelector('#gOk')]"))
    # 18+ : activable, Stars du X visibles
    print('adulte', await pg.evaluate("(()=>{const a=visible().filter(d=>d.cat==='XS').length;S.adult=true;return [a,visible().filter(d=>d.cat==='XS').length]})()"))
    # lien de duel
    p2=await cx.new_page();await p2.goto(U+'#defi-48291300-17-32041');await p2.wait_for_timeout(3000);print('duel',await p2.evaluate("document.querySelector('#takeDuel')!==null||!!SES"))
    # réglages de masquage
    await pg.route('**/config.js',lambda r:r.fulfill(content_type='text/javascript',body=open('site/config.js').read().replace('imagesNonLibres: true','imagesNonLibres: false').replace('starsDuX: true','starsDuX: false').replace('retirerCartes: []','retirerCartes: ["P1"]')))
    await pg.reload();await pg.wait_for_timeout(2500)
    print('masquage',await pg.evaluate("(S.adult=true,[visible().filter(d=>d.cat==='XS').length,DATA.filter(d=>d.img&&/marque déposée|non libre/i.test(d.cred)).length,visible().some(d=>d.id==='P1')])"))
    # toutes les planches
    ok=await pg.evaluate("Promise.all([...new Set(DATA.filter(d=>d.img).map(d=>d.img[0]))].map(n=>new Promise(r=>{const i=new Image();i.onload=()=>r(i.naturalWidth>0);i.onerror=()=>r(false);i.src='img/'+n+'.webp'}))).then(a=>[a.length,a.filter(x=>x).length])");print('planches',ok)
    print('erreurs',err,'externes',ext[:5],'404',bad)
    await b.close()
asyncio.run(main())
