import asyncio, json, re
from playwright.async_api import async_playwright
CFG=open('/home/claude/cc/site/config.js').read().replace("comptes: { cle: '', projet: '' }","comptes: { cle: 'cle-essai', projet: 'demo-culticartes', essai:{auth:'http://127.0.0.1:9099',base:'http://127.0.0.1:8085'} }")
B='http://127.0.0.1:8085/v1/projects/demo-culticartes/databases/(default)/documents'
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--disable-features=LocalNetworkAccessChecks,BlockInsecurePrivateNetworkRequests,PrivateNetworkAccessSendPreflights'])
        async def app(nom):
            c=await b.new_context(viewport={'width':390,'height':844},locale='fr-BE')
            await c.route('**/config.js',lambda r:r.fulfill(body=CFG,content_type='text/javascript'))
            async def page(r):
                x=await r.fetch(); await r.fulfill(response=x,body=(await x.text()).replace("https://firestore.googleapis.com;","https://firestore.googleapis.com http://127.0.0.1:9099 http://127.0.0.1:8085;"))
            await c.route(re.compile(r'8123/(\?.*)?$'),page); await c.add_init_script("delete Navigator.prototype.serviceWorker")
            g=await c.new_page(); g.on('pageerror',lambda e:print(nom,'ERR',e)); g.on('console',lambda m:print(nom,'C',m.text[:160]) if m.type=='error' else None)
            await g.goto('http://localhost:8123/'); await g.wait_for_timeout(2000); await g.click('#gOk'); await g.wait_for_timeout(1200)
            await g.evaluate("closeStage();S.coins=20000;for(const i of ['Z1','Z2','Z3','Z4'])S.cards[i]={n:2,h:0};save();window.__t=[];const _q=toast;toast=(a,b)=>{__t.push(a+' | '+(b||''));_q(a,b)}")
            return g
        et=lambda g,i='Z1':g.evaluate("i=>({pi:S.coins,carte:(S.cards[i]||{n:0}).n,ventes:S.myAuc.map(l=>l.status),mises:Object.keys(S.mbids).length,msg:__t.splice(0)})",i)
        v,a,c=await app('vend'),await app('ach'),await app('troi')
        # 1. mise en vente par l'écran
        await v.click('[data-tab=market]'); await v.click('[data-mt=sell]'); await v.click('[data-sell=Z1]'); await v.wait_for_timeout(300); await v.locator('#sf').scroll_into_view_if_needed(); await v.screenshot(path='m1.png')
        await v.fill('#sfPrice','50'); await v.fill('#sfNow','400'); await v.click('#sfList'); await v.wait_for_timeout(1500); print('1 vendeur',await et(v))
        # 2. l'ami la voit et l'achète
        await a.evaluate("delete S.cards.Z1;S.mbids={}"); await a.click('[data-tab=market]'); await a.wait_for_timeout(1500); print('2 ami voit',await a.evaluate("playerLots().map(l=>[l.d.name,l.start,l.now])"))
        await a.locator('[data-now]').first.scroll_into_view_if_needed(); await a.screenshot(path='m2.png')
        await a.locator('[data-now]').first.click(); await a.locator('[data-now]').first.click(); await a.wait_for_timeout(2000); print('2 ami achète',await et(a))
        await v.evaluate("MARCHE.regler(true)"); await v.wait_for_timeout(800); print('2 vendeur payé',await et(v))
        # 3. surenchères entre deux acheteurs, sans robot (cap bas)
        await v.evaluate("Math.random=()=>0;listAuction(BYID.Z2,false,100,1)"); await v.wait_for_timeout(1200); await v.evaluate("Math.random=()=>.5")
        cap=await v.evaluate("S.myAuc[0].cap")
        for g,m in ((a,cap+100),(c,cap+300)):
            await g.evaluate("MARCHE.rafraichir()"); await g.evaluate("m=>bidLot(playerLots().find(l=>l.d.id==='Z2'),m)",m); await g.wait_for_timeout(700)
        await a.evaluate("MARCHE.regler(true)"); await a.wait_for_timeout(500); print('3 premier dépassé',await et(a,'Z2')); print('3 second mène',await et(c,'Z2'))
        # 4. deux mises au même instant sur la même version
        await v.evaluate("Math.random=()=>0;listAuction(BYID.Z3,false,100,1)"); await v.wait_for_timeout(1200)
        for g in (a,c): await g.evaluate("MARCHE.rafraichir()")
        await asyncio.gather(*[g.evaluate("m=>bidLot(playerLots().find(l=>l.d.id==='Z3'),m)",cap+500) for g in (a,c)]); await a.wait_for_timeout(800)
        print('4 simultané',[(await et(g,'Z3')) for g in (a,c)])
        # 5. retrait refusé avec mise, accepté sans mise
        await v.evaluate("cancelAuction(S.myAuc[0])"); await v.wait_for_timeout(500); await v.evaluate("listAuction(BYID.Z4,false,100,1)"); await v.wait_for_timeout(1000); await v.evaluate("cancelAuction(S.myAuc[0])"); await v.wait_for_timeout(700); print('5 retraits',await et(v,'Z4'))
        # 6. fin d'enchère : une vente de 4 secondes
        await v.evaluate("Math.random=()=>0;listAuction(BYID.Z4,false,100,4/3600)"); await v.wait_for_timeout(900); await a.evaluate("MARCHE.rafraichir()"); await a.evaluate("m=>bidLot(playerLots().find(l=>l.d.id==='Z4'),m)",cap+800); print('6 mise',await et(a,'Z4')); await a.wait_for_timeout(5000)
        await a.evaluate("MARCHE.regler(true)"); await v.evaluate("MARCHE.regler(true)"); await a.wait_for_timeout(900); print('6 gagnant',await et(a,'Z4')); print('6 vendeur',await et(v,'Z4'))
        # 7. sans preneur humain : robot paie
        await v.evaluate("Math.random=()=>.9;listAuction(BYID.Z4,false,10,2/3600)"); await v.wait_for_timeout(3500); await v.evaluate("MARCHE.regler(true)"); await v.wait_for_timeout(500); print('7 robot',await et(v,'Z4'))
        # 8. fraudes
        print('8 fraudes',await a.evaluate("""async([B,vid])=>{const j=await COMPTES.base.renouveler(S.mk.id[S.mk.cur]),me=S.mk.cur,H={Authorization:'Bearer '+j.id_token,'Content-Type':'application/json'};const N=B.split('/v1/')[1]+'/marche/';
          const T=[{fieldPath:'maj',setToServerValue:'REQUEST_TIME'}],c=async w=>(await fetch(B+':commit',{method:'POST',headers:H,body:JSON.stringify({writes:[w]})})).status;const s=x=>({stringValue:x}),i=x=>({integerValue:String(x)}),b=x=>({booleanValue:x});
          const L=[...MARCHE.LOTS.values()].find(x=>x.card==='Z3'),U=(o)=>c({update:{name:N+L.id,fields:o},updateMask:{fieldPaths:Object.keys(o)},updateTransforms:T});
          const F=o=>({update:{name:N+'A'.repeat(20),fields:Object.assign({seller:s(me),card:s('Z1'),holo:b(false),start:i(100),cap:i(0),inc:i(10),now:i(0),bid:i(0),bidder:s(''),status:s('open'),paye:b(false),pris:b(false),expires:{timestampValue:new Date(Date.now()+36e5).toISOString()}},o)},currentDocument:{exists:false},updateTransforms:[...T,{fieldPath:'cree',setToServerValue:'REQUEST_TIME'}]});
          return {mise_plus_basse:await U({bid:i(20),bidder:s(me)}),au_nom_dautrui:await U({bid:i(90000),bidder:s('x')}),acheter_a_1:await U({status:s('vendu'),bid:i(1),bidder:s(me)}),se_dire_gagnant:await U({pris:b(true)}),changer_prix:await U({start:i(10)}),effacer:await c({delete:N+L.id}),vendre_pour_autrui:await c(F({seller:s('x')})),texte_piege:await c(F({card:s('<img>')})),duree_1_an:await c(F({expires:{timestampValue:new Date(Date.now()+3e10).toISOString()}})),prix_negatif:await c(F({start:i(-5)})),temoin_valide:await c(F({}))}}""",[B,'']))
        docs=json.loads(await (await b.contexts[0].request.get(B+'/marche')).text()); print('reste en base',[(d['fields']['card']['stringValue'],d['fields']['status']['stringValue']) for d in docs.get('documents',[])])
        # 9. serveur en panne
        await c.route('**/127.0.0.1:8085/**',lambda r:r.abort()); await c.click('[data-tab=market]'); await c.evaluate("MARCHE.rafraichir()"); await c.wait_for_timeout(600); print('9 panne',await c.inner_text('#mkNote'))
        await b.close()
asyncio.run(main())
