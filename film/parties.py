"""Les parties filmées. python3 parties.py -s [noms] : images de contrôle ; sans -s : vidéos."""
import asyncio,sys
from film import *
AVANT="""()=>{const pris=%s;const I=DATA.filter(d=>/Public domain|CC0/.test(d.cred||'')&&!['XS','X','XP','DG','C'].includes(d.cat)&&!pris.includes(d.id));
 I.forEach((d,i)=>{if(i%%4==0)S.cards[d.id]={n:1,h:0,t:1}});S.intro=true;S.coins=2140;S.inv={bronze:1,argent:1,or:2,mythique:0};S.stats={played:240,found:171};S.xp=2600;S.freeAt=Date.now()+5e6;
 checkBadges();save();updateHeader();render();
 document.head.insertAdjacentHTML('beforeend','<style>#shareRes{visibility:hidden!important}#fb{font-size:20px!important;line-height:1.25!important;font-weight:700!important}.sugg{display:none!important}.sugg.vu{display:block!important}#toasts{display:none}</style>')}"""
async def partie(b,n,still,ids,graine=1):
    f=Film(n,still,graine);await f.ouvrir(b,avant=AVANT%json.dumps(ids))
    await f.g.evaluate("i=>{S.pack={ids:[i,i,i],idx:0};startSession('pack',S.pack.ids,{},0)}",ids[0]);await f.p.evaluate("document.body.style.background=getComputedStyle(document.getElementById('jeu').contentDocument.getElementById('stage')).backgroundColor")
    await f.avance(.7);return f
async def ouvre(f):
    """Du plan large au clavier."""
    await f.doigt('#guessInput',clic=False);await f.clavier(haut=None);await f.pose(.25);await f.att(.2)
async def rate(f,lire=.9):
    """La réponse part, le jeu refuse avec le plus grand sérieux."""
    await f.valide(haut=None);await f.pose(.16);await f.att(lire+.45)
async def gagne(f,tenir=1.5):
    await f.valide(haut=None);f.vers('k',0,.25,sortie);await f.g.evaluate("stage.style.paddingBottom='';stage.scrollTop=0")
    f.cam(1.0,540,760,.3);f.vers('y',60,.3);await f.att(.75);await f.net();await f.cadre('#flip',1.5,820,.9);await f.att(tenir)
async def mouton(b,n,st):
    f=await partie(b,n,st,['Z98'],2);await f.plan('.clue.new',1.28,760,0);await f.vue();await f.att(1.25)
    await ouvre(f);await f.tape('mon téléphone',11);await f.vue();await f.att(.25);await rate(f,1.1);await f.vue()
    await f.tape('mon pull',10);await f.att(.2);await rate(f,.8);await f.vue();await f.att(.35)
    await f.tape('ah',7);await f.att(.45);await f.efface(2);await f.tape('mouton',11);await f.vue();await gagne(f);await f.vue();await f.fin()
async def chat(b,n,st):
    f=await partie(b,n,st,['N39'],5);await f.plan('.clue.new',1.03,760,0);await f.vue();await f.att(1.5)
    await ouvre(f);await f.tape('moi',6);await f.vue();await f.att(.35);await rate(f,1.15);await f.vue();await f.att(.5)
    await f.tape('moi enrhumé',10);await f.vue();await f.att(.3);await rate(f,1.0);await f.vue();await f.att(1.0)
    await f.tape('toujours m',10);await f.att(.5);await f.efface(10,20);await f.tape('chat',9);await f.vue();await gagne(f);await f.vue();await f.fin()
async def moustique(b,n,st):
    f=await partie(b,n,st,['N50'],7);await f.plan('.clue.new',1.2,760,0);await f.vue();await f.att(1.4)
    await ouvre(f);await f.tape('requin',13);await f.vue();await rate(f,.8);await f.vue();await f.att(.7)
    await f.tape('requin femelle',12);await f.vue();await f.att(.3);await rate(f,1.1);await f.vue();await f.att(.8)
    await f.saut(20);await f.att(.6);await f.vue();await f.tape('ah mais',11);await f.att(.3);await f.efface(7,22);await f.tape('moustique',14);await f.vue();await gagne(f);await f.vue();await f.fin()
async def paresseux(b,n,st):
    f=await partie(b,n,st,['N17'],4);await f.plan('.clue.new',1.03,760,0);await f.vue();await f.att(1.3)
    await ouvre(f);await f.tape('un rocher',11);await f.att(.2);await rate(f,.8);await f.vue();await f.att(1.5)
    await f.tape('mon coloc',9);await f.vue();await f.att(.4);await rate(f,1.2);await f.vue();await f.att(.6)
    await f.tape('mon coloc nage',10);await f.att(.4);await f.efface(14,24);await f.tape('paresseux',12);await f.vue();await gagne(f);await f.vue();await f.fin()
async def etoile(b,n,st):
    f=await partie(b,n,st,['Z50'],9);await f.plan('.clue.new',1.2,760,0);await f.vue();await f.att(1.3)
    await ouvre(f);await f.tape('moi le lundi',11);await f.vue();await f.att(.2);await rate(f,1.0);await f.vue();await f.att(.4)
    await f.tape('un lézard',12);await rate(f,.6);await f.att(.6);await f.tape('une méduse',12);await rate(f,.6);await f.vue();await f.att(.9);await f.tape('un poulpe à 5 bras',14);await rate(f,.8);await f.vue()
    await f.saut(23.2);await f.plan('.rtimer',1.0,300,0);await f.pose(0);await f.vue();await f.att(1.6);await f.tape('mais oui',14);await f.efface(8,26);await f.tape('étoile de m',7.5);await f.vue()
    for _ in range(60):
        if await f.g.evaluate("SES.round.over"):break
        await f.att(.1)
    await f.g.evaluate("stage.style.paddingBottom='';stage.scrollTop=0");f.vers('k',0,.25,sortie);f.cam(1,540,760,.2);f.vers('y',60,.2);await f.g.evaluate("document.querySelectorAll('.result .fact,.result~*,.result>:not(.flip):not(.verdict)').forEach(e=>e.style.visibility='hidden')");await f.att(1.0);await f.vue();await f.att(1.2);await f.vue();await f.fin()
async def poulpe(b,n,st):
    f=await partie(b,n,st,['N1'],6);await f.g.evaluate("document.querySelector('#guessInput').focus({preventScroll:true});stage.style.paddingBottom='420px'");await f.avance(.3);f.o['k']=1;await f.pose(0);await f.vue();await f.att(2.7)
    await f.tape('poulpe',11);await f.att(.12);await f.vue();await gagne(f,2.3);await f.vue();await f.fin()
async def saturne(b,n,st):
    f=await partie(b,n,st,['N38'],8);await f.g.evaluate("document.querySelector('#guessInput').focus({preventScroll:true});stage.style.paddingBottom='420px'");await f.avance(.3);f.o['k']=1;await f.pose(0);await f.vue();await f.att(3.0)
    await f.tape('saturne',11);await f.att(.12);await f.vue();await gagne(f,2.2);await f.vue();await f.fin()
async def elan(b,n,st):
    f=await partie(b,n,st,['Z38'],3);await f.plan('.clue.new',1.2,760,0);await f.vue();await f.att(1.4)
    await ouvre(f);await f.tape('pain au chocolat',12);await f.vue();await f.att(.25);await rate(f,1.1);await f.vue();await f.att(.3)
    await f.tape('un grand pain au chocolat',15);await f.vue();await f.att(.3);await rate(f,1.1);await f.vue();await f.att(.4)
    await f.tape('élan',8);await f.vue();await gagne(f);await f.vue();await f.fin()
async def kouign(b,n,st):
    f=await partie(b,n,st,['I22'],12);await f.plan('.clue.new',1.1,760,0);await f.vue();await f.att(1.4)
    await ouvre(f);await f.tape('queen amann',12);await f.vue();await f.att(.15);await rate(f,.7);await f.vue()
    await f.tape('kwinia mane',12);await f.att(.15);await rate(f,.6);await f.tape('couine aman',12);await f.att(.15);await rate(f,.6);await f.vue();await f.tape('kouing aman',12);await f.att(.15);await rate(f,.8);await f.vue()
    r=await f.g.evaluate("(SES.round.deadline-Date.now())/1000");await f.saut(max(0,r-5.6));await f.pose(0);await f.vue();await f.att(.9);await f.tape('kouig',9);await f.att(.35);await f.efface(2,12);await f.tape('ing',6);await f.att(.3);await f.efface(2,10);await f.vue();await f.tape('nig',5)
    await perdu(f)
async def perdu(f):
    for _ in range(70):
        if await f.g.evaluate("SES.round.over"):break
        await f.att(.1)
    await f.vue();await f.g.evaluate("stage.style.paddingBottom='';stage.scrollTop=0;document.querySelectorAll('.result .fact,.result~*,.result>:not(.flip):not(.verdict)').forEach(e=>e.style.visibility='hidden')");f.vers('k',0,.25,sortie);f.cam(1,540,760,.2);f.vers('y',60,.2);await f.att(.8);await f.net();await f.vue();await f.att(1.4);await f.fin()
async def chrono(b,n,st):
    L=[('G15','vatican'),('I17','mille-feuille'),('N1','poulpe'),('M36','zone 51'),('G20','chine'),('I11','croque-monsieur'),('Z26','colibri'),('N34','dodo')]
    f=Film(n,st,3);await f.ouvrir(b,avant=AVANT%json.dumps([x for x,_ in L]))
    await f.g.evaluate("i=>{S.chronoBest=7;startChrono();CH.pool=i;drawChrono()}",[x for x,_ in L]);await f.p.evaluate("document.body.style.background=getComputedStyle(document.getElementById('jeu').contentDocument.getElementById('stage')).backgroundColor")
    f.o['k']=1;await f.g.evaluate("document.querySelector('#guessInput').focus({preventScroll:true});stage.style.paddingBottom='420px'");await f.avance(.7);await f.pose(0,z=.87);f.cap('objectif : 8 en une minute',1.9,1195,70);await f.vue();await f.att(1.3)
    for i,(c,m) in enumerate(L):
        if i==len(L)-1:
            r=await f.g.evaluate("(CH.end-Date.now())/1000");await f.saut(max(0,r-2.4));await f.att(1.3);await f.vue();await f.tape("dod",4)
            break
        if i:
            await f.pose(.12,z=.87);await f.att(.55 if i<5 else .4);await f.saut(5.4)
        await f.pose(.1,z=.87);await f.tape(m,15);await f.valide(haut=None);await f.att(.25)
        if i in(0,3):await f.vue()
    for _ in range(40):
        if await f.g.evaluate("CH.done"):break
        await f.att(.1)
    f.vers('k',0,.25,sortie);await f.g.evaluate("stage.style.paddingBottom='';stage.scrollTop=0");f.cam(1,540,760,.2);f.vers('y',90,.2);await f.att(.6);await f.vue();await f.att(1.6);await f.vue();await f.fin()
async def pack(b,n,st):
    # Suspendue : le tirage est choisi, le spectateur croirait à un coup de chance.
    f=Film(n,st,3);await f.ouvrir(b,avant=AVANT%'[]')
    t=await f.g.evaluate("""()=>{const bien=['D124','N42','N22','D122'];const d0=drawCards;let k=0,r;const libre=x=>/Public domain|CC0/.test(x.d.cred||'')&&x.d.id!=='M69'&&['N','Z','I','D','M','G','Q','K'].includes(x.d.cat);
      for(const i of bien)delete S.cards[i];const pool=DATA.filter(d=>libre({d}));do{r=d0('or');k++}while(k<5000&&!(r[4].d.rar==='l'&&!'lm'.includes(r[3].d.rar)&&r[0].d.rar==='c'));
      const vus=new Set();r=r.map((x,i)=>{let d;const p=i===4?bien.map(q=>BYID[q]):pool.filter(q=>q.rar===x.d.rar&&!vus.has(q.cat)&&!S.cards[q.id]);d=i===4?p[0]:p[Math.floor(Math.random()*p.length)];vus.add(d.cat);return {d,holo:false}});
      window.drawCards=drawCards=()=>r;openPackType('or');return k+' '+r.map(x=>x.d.name+x.d.rar).join()}""");print(t)
    await f.p.evaluate("document.body.style.background=getComputedStyle(document.getElementById('jeu').contentDocument.getElementById('stage')).backgroundColor")
    f.cam(1.15,540,800,0);f.o['y']=60;await f.vue();await f.att(.5);await f.doigt('#bigPack',True);await f.att(1.0);f.cam(1,540,900,.3);f.vers('y',300,.3);await f.att(.75);await f.vue()
    for i in range(4):
        await f.doigt(f'.pk[data-i="{i}"]');await f.att(.62 if i<3 else .9)
    await f.vue();await f.g.evaluate("packSum.style.opacity=0;packNext.style.opacity=0;revealAll.style.opacity=0");f.cap('attends',1.7,1420,96);await f.cadre('.pk[data-i="4"]',2.0,960,1.1);await f.att(1.5);await f.vue();await f.doigt('.pk[data-i="4"]');await f.att(.62);await f.net();await f.att(.1);await f.vue();await f.att(1.7);await f.vue()
    await f.g.evaluate("packSum.style.opacity=1;packNext.style.opacity=1");f.cam(1,540,900,.35);f.vers('y',300,.35);await f.att(.7);await f.doigt('#packNext');await f.att(.25);await f.doigt('#bigPack');await f.att(.45);await f.vue();await f.fin()
S=dict(saturne=saturne,elan=elan,kouign=kouign,poulpe=poulpe,mouton=mouton,chat=chat,moustique=moustique,paresseux=paresseux,etoile=etoile,chrono=chrono,pack=pack)
if __name__=='__main__':
    a=[x for x in sys.argv[1:] if x!='-s'] or [x for x in S if x!='pack'];asyncio.run(lancer(S,a,'-s' in sys.argv))
