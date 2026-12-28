import asyncio, json, re
from playwright.async_api import async_playwright
U='http://localhost:8123/'; MAIL='joueur@example.com'; PW='zebre-raye-42'
CFG=open('/home/claude/cc/site/config.js').read().replace("comptes: { cle: '', projet: '' }","comptes: { cle: 'cle-essai', projet: 'demo-culticartes', essai:{auth:'http://127.0.0.1:9099',base:'http://127.0.0.1:8085'} }")
Q="(()=>({c:nCards(),pi:S.coins,joue:S.stats.played,jour:((S.daily[today()]||{}).res||[]).length,compte:!!S.compte,etat:COMPTES.etat().etat}))()"
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--disable-features=LocalNetworkAccessChecks,BlockInsecurePrivateNetworkRequests,PrivateNetworkAccessSendPreflights'])
        async def app(nom,w,h,vide=False):
            c=await b.new_context(viewport={'width':w,'height':h},locale='fr-BE',timezone_id='Europe/Brussels')
            if not vide: await c.route('**/config.js',lambda r:r.fulfill(body=CFG,content_type='text/javascript'))
            # la CSP du site n'autorise que Google : on l'élargit seulement pour le simulateur
            async def page(r):
                x=await r.fetch(); await r.fulfill(response=x,body=(await x.text()).replace('https://firestore.googleapis.com"','https://firestore.googleapis.com http://127.0.0.1:9099 http://127.0.0.1:8085"').replace("https://firestore.googleapis.com;","https://firestore.googleapis.com http://127.0.0.1:9099 http://127.0.0.1:8085;"))
            if not vide: await c.route(re.compile(r'8123/(\?.*)?$'),page)
            await c.add_init_script("delete Navigator.prototype.serviceWorker")
            g=await c.new_page(); g.on('pageerror',lambda e:print(nom,'ERR',e)); g.on('console',lambda m:print(nom,'C',m.type,m.text[:200]) if m.type in('error','warning') else None)
            await g.goto(U); await g.wait_for_timeout(2500); return c,g
        async def creer(g,m,mail,pw):
            if m: await g.click(m)
            await g.fill('#cMail',mail); await g.fill('#cMdp',pw); await g.click('#cOk'); await g.wait_for_timeout(5500)
        # 0. sans configuration : rien ne change
        c0,g0=await app('vide',390,844,True); print('0 sans réglage :',await g0.evaluate("[typeof COMPTES,!!document.querySelector('#gCompte')]")); await c0.close()
        # 1. téléphone : invité, joue, puis crée un compte
        ct,t=await app('tel',390,844); await t.screenshot(path='c1.png'); await t.click('#gOk'); await t.wait_for_timeout(1500)
        for m in ['zebre','brahma','cyberpunk 2077']:
            await t.fill('.guess input',m); await t.keyboard.press('Escape'); await t.click('button:has-text("Valider")'); await t.wait_for_timeout(1000)
            x=t.locator('#stage button:visible',has_text='arte suivante')
            if not await x.count(): x=t.locator('#stage button:visible',has_text='résultat')
            await x.first.click(); await t.wait_for_timeout(900)
        await t.click('#quit'); await t.wait_for_timeout(600); print('1 invité',await t.evaluate(Q))
        await t.locator('#cInvite').scroll_into_view_if_needed(); await t.screenshot(path='c2.png')
        await t.click('#cInvite #cCreer'); await t.wait_for_timeout(300); await t.screenshot(path='c3.png')
        await t.fill('#cMail',MAIL); await t.fill('#cMdp','court'); await t.click('#cOk'); print('  mot de passe court :',await t.inner_text('.cpt .err'))
        await creer(t,None,MAIL,PW); print('1 compte créé',await t.evaluate(Q)); await t.click('[data-tab=profile]'); await t.wait_for_timeout(500); await t.screenshot(path='c4.png')
        # 2. ordinateur : connexion depuis la porte
        co,o=await app('ordi',1200,800); await o.click('#gCompte'); await o.wait_for_timeout(300)
        await creer(o,None,MAIL,'mauvais-mdp'); print('  mauvais mot de passe :',await o.inner_text('.cpt .err'))
        await creer(o,None,MAIL,PW); print('2 ordinateur',await o.evaluate(Q)); await o.screenshot(path='c5.png')
        # 3. l'ordinateur gagne, le téléphone suit
        await o.evaluate("S.coins+=1000;S.cards.Z2={n:1,h:0};save();COMPTES.synchro()"); await o.wait_for_timeout(1500)
        await t.evaluate("COMPTES.synchro({tirer:true})"); await t.wait_for_timeout(5500); print('3 téléphone suit',await t.evaluate(Q))
        # 4. conflit : les deux jouent sans se synchroniser
        await o.evaluate("S.cards.Z3={n:1,h:0};save();COMPTES.synchro()"); await o.wait_for_timeout(1200)
        await t.evaluate("S.cards.Z5={n:1,h:0};save();COMPTES.synchro()"); await t.wait_for_timeout(5500); print('4 conflit, téléphone',await t.evaluate(Q),await t.evaluate("['Z3','Z5'].map(i=>!!S.cards[i])"))
        # 5. données locales abîmées : le compte doit gagner
        await o.evaluate("save=()=>{};localStorage.setItem(LS_KEY,'{abime')"); await o.reload(); await o.wait_for_timeout(9000); print('5 ordi abîmé puis réparé',await o.evaluate(Q))
        # 6. hors ligne
        await o.context.set_offline(True); await o.evaluate("S.coins+=1;save();COMPTES.synchro()"); await o.wait_for_timeout(900); print('6 hors ligne',await o.evaluate(Q)); await o.context.set_offline(False); await o.wait_for_timeout(2500); print('  revenu',await o.evaluate(Q))
        # 7. fermeture juste après un gain
        await t.evaluate("COMPTES.synchro({tirer:true})"); await t.wait_for_timeout(5000)
        await t.evaluate("S.cards.Z6={n:1,h:0};save();Object.defineProperty(document,'hidden',{value:true,configurable:true});document.dispatchEvent(new Event('visibilitychange'))"); await t.wait_for_timeout(100); await t.close(); await o.wait_for_timeout(1200)
        await o.evaluate("COMPTES.synchro({tirer:true})"); await o.wait_for_timeout(5500); print('7 gain envoyé à la fermeture',await o.evaluate("!!S.cards.Z6"))
        # 8. déconnexion
        await o.click('[data-tab=profile]'); await o.click('#cSortir'); await o.wait_for_timeout(5000); print('8 déconnecté',await o.evaluate(Q),await o.evaluate("localStorage.getItem('cc-compte')"))
        # 9. autre compte, puis tentative de lecture du premier
        await o.click('[data-tab=profile]'); await o.click('#cCreer'); await creer(o,None,'autre@example.com',PW); print('9 autre compte',await o.evaluate(Q))
        # 10. suppression
        t2=await ct.new_page(); await t2.goto(U); await t2.wait_for_timeout(5000); uid=await t2.evaluate("COMPTES.etat().X.uid")
        r=await o.evaluate("async u=>{const h={Authorization:'Bearer '+COMPTES.etat().X.jeton};const b='http://127.0.0.1:8085/v1/projects/demo-culticartes/databases/(default)/documents/saves';return [(await fetch(b+'/'+u,{headers:h})).status,(await fetch(b,{headers:h})).status,(await fetch(b+'/'+u)).status,(await fetch(b+'/'+u,{method:'DELETE',headers:h})).status]}",uid); print('  vol : lire, lister, sans compte, effacer ->',r)
        await t2.click('[data-tab=profile]'); await t2.wait_for_timeout(400); await t2.click('#cSuppr'); await t2.fill('#cMdp',PW); await t2.click('#cOk'); await t2.wait_for_timeout(6000); print('10 supprimé',await t2.evaluate(Q))
        await t2.click('[data-tab=profile]'); await t2.click('#cEntrer'); await creer(t2,None,MAIL,PW); print('  reconnexion refusée :',await t2.inner_text('.cpt .err'))
        await t2.click('[data-m=oubli]'); await t2.click('#cOk'); await t2.wait_for_timeout(900); print('  oubli :',await t2.inner_text('.cpt .sheet p'))
        print('légal',await t2.evaluate("Object.keys(DOCS).map(k=>DOCS[k][1]().length)"))
        await b.close()
asyncio.run(main())
