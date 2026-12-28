"""Mèmes : une phrase, des cartes, une vraie musique. python3 memes.py -s [noms] : images ; sans -s : vidéos."""
import asyncio,sys,subprocess,os
SON=os.environ.get('SON',os.path.join(os.path.dirname(os.path.abspath(__file__)),'son'))
from film import *
Film.scene='memes.html'
ETAT={'complet':True,'consent':True,'intro':True,'son':False,'coins':2140,'stats':{'played':240,'found':171}}
PREP="""()=>{const q=document.querySelector('.gate');if(q)q.remove();S.son=false;S.inv={bronze:0,argent:0,or:3,mythique:0};S.freeAt=Date.now()+9e6;
 document.head.insertAdjacentHTML('beforeend',`<style>#toasts{display:none}#packSum,#packNext{visibility:hidden!important}#gros{position:fixed;inset:0;z-index:9999;display:none;background:#1b2e2c}
 #gros .c{position:absolute;left:50%;top:0;width:var(--l,300px);transform:translate(-50%,var(--y,200px)) scale(var(--e,1)) rotate(var(--r,0deg))}#gros .c>*,#gros .face{--w:var(--l)!important;width:100%!important}
 #gros .flip{width:100%!important}</style>`);document.body.insertAdjacentHTML('beforeend','<div id=gros></div>');
 window.N=n=>DATA.find(d=>d.name.toLowerCase()===n.toLowerCase());
 window.gros=(L,o={})=>{const g=document.getElementById('gros');g.style.display=L?'block':'none';if(!L)return;g.innerHTML=L.map(x=>{const d=N(x.n);if(!d)throw x.n;return `<div class=c style="--l:${x.l||300}px;--y:${x.y||185}px;--r:${x.r||0}deg;margin-left:${x.x||0}px">${x.dos?`<div class=flip id=gf><div class=flip-inner>${cardBack(d,{cls:'face back-face'})}${cardFace(d,{cls:'face front-face',holo:!!x.holo})}</div></div>`:cardFace(d,{own:true,holo:!!x.holo})}</div>`}).join('');lazyBg(g)};
 save();updateHeader();render()}"""
class Meme(Film):
    async def pret(s,b,charge=()):
        await s.ouvrir(b,etat=ETAT,avant=PREP)
        for n in charge: await s.g.evaluate("n=>gros([{n}])",n);await asyncio.sleep(.5)
        await s.g.evaluate("gros(null)");await s.avance(.3)
    async def txt(s,t='',y=250,f=64,nu=False,noir=False): await s.p.evaluate("a=>txt(...a)",[t,y,f,nu,noir])
    async def bte(s,t='',y=190,f=56): await s.p.evaluate("a=>bte(...a)",[t,y,f])
    async def dos(s,n,**k): await s.gros([dict(dict(n=n,dos=1,l=262,y=236),**k)])
    async def flip(s,vue=True):
        await s.g.evaluate("gf.classList.add('flipped')");await s.att(.5);await s.net()
        if vue: await s.vue()
    async def gros(s,L): await s.g.evaluate("L=>gros(L)",L);await asyncio.sleep(.25)
    async def finir(s,pistes):
        """pistes : [(fichier, début dans le morceau, moment dans la vidéo, durée, gain, fondu d'entrée)]"""
        if s.still: await s.cx.close();return
        s.ff.stdin.close();s.ff.wait();await s.cx.close();T=s.t
        ent=[];f=[]
        for i,(fi,ss,at,d,g,fe) in enumerate(pistes):
            ent+=['-ss',str(ss),'-t',str(d),'-i',f'{SON}/{fi}'];f.append(f"[{i}:a]aresample=44100,aformat=channel_layouts=stereo,dynaudnorm=f=250:g=7:p=0.85,volume={g},afade=t=in:d={fe},afade=t=out:st={max(0,d-0.12):.3f}:d=0.12,adelay={int(at*1000)}:all=1[a{i}]")
        f.append(''.join(f'[a{i}]' for i in range(len(pistes)))+f"amix=inputs={len(pistes)}:normalize=0,apad,atrim=0:{T:.3f}[o]")
        subprocess.run(['ffmpeg','-y','-v','error',*[x for p in [ent] for x in p],'-filter_complex',';'.join(f),'-map','[o]','-c:a','pcm_f32le',f'{s.nom}.wav'],check=True)
        import re as _r;m=subprocess.run(['ffmpeg','-i',f'{s.nom}.wav','-af','ebur128','-f','null','-'],capture_output=True,text=True).stderr;I=float(_r.findall(r'I:\s+(-?[\d.]+) LUFS',m)[-1])
        subprocess.run(['ffmpeg','-y','-v','error','-i',f'{s.nom}.tmp.mp4','-i',f'{s.nom}.wav','-af',f'volume={-14-I:.2f}dB,alimiter=limit=0.84:level=false','-map','0:v','-map','1:a','-c:v','copy','-c:a','aac','-ar','44100','-b:a','192k','-movflags','+faststart',f'{s.nom}.mp4'],check=True);os.remove(f'{s.nom}.tmp.mp4');os.remove(f'{s.nom}.wav');print(s.nom,round(T,1),'s',flush=True)
G="Musopen DVD/Grieg - Peer Gynt/Peer Gynt Suite No. 1, Op. 46 - "
ROI=G+"IV. In the Hall Of The Mountain King.mp3";AASE=G+"II. Aase's Death.mp3";MATIN=G+"I. Morning.mp3"
FLUTE="Musopen DVD/Mozart - Magic Flute Overture/Magic Flute Overture.mp3";ITAL="Musopen DVD/Mendelssohn - Italian Symphony/Symphon No. 4 in A Major, Op. 90 'Italian' - I. Allegro vivace.mp3"
EGM="Musopen DVD/Beethoven - Egmont Overture Op. 84/Egmont Overture Op. 84.mp3";ARIA="Musopen DVD/Goldberg Variations/Goldberg Variations, BWV 988 - Aria.mp3"
M40="Musopen DVD/Mozart - Symphony No 40 in G Minor /Symphony No. 40 in G Minor, K. 550 - IV. Allegro assai.mp3"
P={}
def meme(f): P[f.__name__]=f;return f
@meme
async def poissons(b,n,st):
    f=Meme(n,st);await f.pret(b)
    k=await f.g.evaluate("()=>{const I=DATA.filter(d=>/Public domain|CC0/.test(d.cred||'')&&themeOf(d)==='Poissons');S.cards={};I.forEach(d=>S.cards[d.id]={n:1,h:0,t:1});save();updateHeader();setTab('album');for(let i=0;i<4;i++){const m=[...document.querySelectorAll('button')].find(b=>/Afficher plus/.test(b.innerText));if(m)m.click()}lazyBg(document);return I.length+' '+document.documentElement.scrollHeight}");print(k)
    for y in range(0,6200,500): await f.g.evaluate("y=>scrollTo(0,y)",y);await asyncio.sleep(.25);await f.p.clock.run_for(100)
    await f.g.evaluate("scrollTo(0,0)");await asyncio.sleep(1)
    await f.txt("« et toi, t'as une passion\ndans la vie ? »",860,68,True,True);await f.vue();await f.att(2.6);await f.txt()
    H=await f.g.evaluate("document.documentElement.scrollHeight-innerHeight");D=8.2;t0=f.t;v=0
    while f.t-t0<D:
        p=(f.t-t0)/D;y=H*.93*(0 if p<.09 else ((p-.09)/.91)**1.7);await f.g.evaluate("y=>scrollTo(0,y)",y)
        if v<4 and p>[.02,.35,.7,.97][v]:await f.vue();v+=1
        await f.image()
    await f.finir([(ARIA,5.7,0,2.62,1.7,.05),(ROI,102.45,2.6,8.3,1.1,.01)])
@meme
async def pote(b,n,st):
    f=Meme(n,st);A=['Zone 51','Excalibur','Kraken','Dragon','Tour Eiffel'];B=['Merlan','Persil','Seigle','Concombre','Pain grillé'];await f.pret(b,A+B)
    async def pack(L):
        await f.g.evaluate("L=>{const r=L.map(n=>({d:N(n),holo:false}));L.forEach(n=>delete S.cards[N(n).id]);S.inv.or=3;window.drawCards=drawCards=()=>r;openPackNow('or');lazyBg(document)}",L);await asyncio.sleep(.6);await f.g.evaluate("revealAll.style.visibility='hidden';document.querySelector('.pack-open p').style.visibility='hidden'")
    await pack(A);await f.avance(.3);f.cam(1.0,540,960,0);f.o['y']=430;await f.txt("mon pote qui ouvre\nson tout premier paquet",270,66);await f.vue()
    await f.att(.7)
    for i in range(5): await f.g.evaluate("i=>document.querySelectorAll('.pk')[i].click()",i);await f.att(.42)
    await f.net();await f.g.evaluate("packSum.style.visibility='hidden';packNext.style.visibility='hidden'");await f.att(1.5);await f.vue();t1=f.t
    await pack(B);await f.avance(.3);await f.txt("moi, 214 paquets plus tard",320,66);await f.att(.9)
    for i in range(5): await f.g.evaluate("i=>document.querySelectorAll('.pk')[i].click()",i);await f.att(.75 if i<4 else .7)
    await f.net();await f.g.evaluate("packSum.style.visibility='hidden';packNext.style.visibility='hidden'");await f.att(.7);f.o['y']=0;await f.txt();await f.gros([dict(n='Pain grillé',l=340,y=120)]);f.cam(1.12,540,900,2.6,lambda p:p);await f.att(2.6);await f.vue()
    await f.finir([(ITAL,37.25,0,t1,1.0,.02),(AASE,45.5,t1,f.t-t1,1.0,.05)])
@meme
async def libellule(b,n,st):
    f=Meme(n,st);await f.pret(b,['Libellule déprimée']);await f.gros([dict(n='Libellule déprimée',dos=1,y=190)]);await f.txt("lundi matin. j'ouvre un paquet\npour me remonter le moral",215,64);f.cam(1,540,960,0);await f.vue();await f.att(2.3)
    f.o['dx'],f.o['dy']=560,1050;f.vers('da',1,.08);await f.att(.12);await f.g.evaluate("gf.classList.add('flipped')");f.vers('da',0,.2);t=f.t;await f.att(.65);await f.net();await f.vue()
    f.cam(1.05,540,900,3.6);await f.att(3.7);await f.vue();await f.finir([(MATIN,F['matin'],0,t,.6,.1),(AASE,45.4,t,f.t-t,1.0,.05)])
@meme
async def nuit(b,n,st):
    L=[('20:00','Les Mangeurs de pommes de terre'),('22:30','Fou du roi'),('23:59','Prise de la Bastille'),('00:01','Le Baiser'),('02:40','La Ronde de nuit'),('05:15','Le Radeau de La Méduse'),('13:00','Le Cri')]
    f=Meme(n,st);await f.pret(b,[x for _,x in L]);f.cam(1,540,960,0)
    await f.txt("mon 31 décembre\nraconté par mes cartes",860,72,True,True);await f.vue();await f.att(1.8)
    for i,(h,c) in enumerate(L):
        await f.gros([dict(n=c,l=316,y=165)]);await f.txt(h,215,96);await f.vue();f.cam(1.0,540,960,0);d=1.8 if i<6 else 2.4;f.cam(1.05,540,1050,d,lambda p:p);await f.att(d)
    await f.finir([(M40,4.0,0,f.t+.05,1.0,.02)])
@meme
async def nicoise(b,n,st):
    L=['Concombre','Pomme de terre','Persil','Thon jaune','Anchois péruvien']
    f=Meme(n,st);await f.pret(b,L);f.cam(1,540,960,0)
    for i,c in enumerate(L):
        await f.gros([dict(n=c,l=300,y=190,r=[-3,2,-1.5,3,-2][i])]);await f.txt("6 heures à ouvrir des paquets\nje fais le bilan",215,64)
        if i in(0,3):await f.vue()
        await f.att(1.25 if i==0 else .9)
    pos=[(-128,215,-5),(0,205,2),(128,217,5),(-66,395,-3),(66,397,4)]
    await f.gros([dict(n=c,l=126,x=x,y=y,r=r) for c,(x,y,r) in zip(L,pos)]);await f.txt("bon.\nce soir c'est salade niçoise",215,64);await f.vue();await f.att(2.8);await f.finir([(MATIN,F['matin'],0,f.t,1.1,.1)])
@meme
async def pou(b,n,st):
    f=Meme(n,st);await f.pret(b,['Pou du pubis']);await f.gros([dict(n='Pou du pubis',dos=1,y=190,holo=1)]);await f.txt("ma carte la plus rare\nj'ai mis trois semaines à l'avoir",215,64);f.cam(1,540,960,0);await f.vue();f.cam(1.05,540,960,3.0,lambda p:p*p);await f.att(3.0)
    await f.g.evaluate("gf.classList.add('flipped')");t=f.t;await f.att(.65);await f.net();await f.vue();f.cam(1.0,540,960,.25,sortie);await f.att(3.4-(f.t-t));await f.txt("et elle est brillante",250,70);await f.vue();await f.att(2.7);await f.finir([(ROI,4.3,0,t,1.6,.15),(FLUTE,1.5,t,f.t-t,1.0,.01)])
# ---------- Deuxième série : trouver la réponse soi-même ----------
@meme
async def oncle(b,n,st):
    f=Meme(n,st);L=[("c'est l'animal le plus meurtrier\npour l'homme",'Moustique'),("il a trois cœurs\net son sang est bleu",'Poulpe'),("elle flotterait\ndans une baignoire géante",'Saturne')]
    await f.pret(b,[c for _,c in L]+['Napoléon Bonaparte']);f.cam(1,540,960,0)
    await f.txt("je teste les indices du jeu\nsur mon oncle",860,72,True,True);await f.vue();await f.att(1.7)
    for i,(q,c) in enumerate(L):
        await f.dos(c);await f.txt();await f.bte(q);await f.att(1.45 if i else 1.7);await f.txt("mon oncle : napoléon",440,68);await f.vue();await f.att(.8);await f.flip(i==0);await f.att(.45)
    await f.dos('Napoléon Bonaparte',holo=1);await f.txt();await f.bte("né à ajaccio en 1769,\nempereur des français");await f.att(1.6);await f.txt("mon oncle : ah là je sèche",440,68);await f.vue();await f.att(1.5);t=f.t
    await f.flip();await f.att(2.2);await f.finir([(ROI,4.3,0,t,1.0,.1),(FLUTE,1.5,t,f.t-t,1.0,.01)])
@meme
async def fier(b,n,st):
    f=Meme(n,st);L=['Kraken','Dragon','Tour Eiffel'];await f.pret(b,L+['Paresseux']);f.cam(1,540,960,0)
    for i,c in enumerate(L):
        await f.gros([dict(n=c,l=262,y=236)]);await f.txt(["trouvé dans un paquet","trouvé dans un paquet","trouvée dans un paquet"][i],330,68)
        if i==0: await f.vue()
        await f.att(1.0 if i==0 else .8)
    t=f.t;await f.gros([dict(n='Paresseux',l=286,y=214,holo=1)]);await f.txt("trouvé tout seul.\nau premier indice.",230,76);f.cam(1.05,540,970,4.6,lambda p:p);await f.att(.6);await f.vue();await f.att(4.0);await f.vue()
    await f.finir([(ARIA,5.7,0,t,1.3,.05),(ITAL,37.25,t,f.t-t,1.0,.01)])
@meme
async def pere(b,n,st):
    f=Meme(n,st);await f.pret(b,['Chat']);f.cam(1,540,960,0);await f.dos('Chat');await f.bte("indice 1 : il passe environ\ndeux tiers de sa vie à dormir");await f.vue();await f.att(2.3)
    await f.txt("ma mère, depuis la cuisine :\nton père",400,64);await f.vue();await f.att(1.9);await f.txt();await f.bte("indice 2 : il ne sent pas\nle goût sucré");await f.att(1.9)
    await f.txt("ah non.\npas ton père",400,64);await f.vue();await f.att(1.7);await f.flip();await f.txt();await f.bte();await f.att(1.9);await f.finir([(ITAL,.4,0,f.t,1.0,.02)])
@meme
async def baleine(b,n,st):
    f=Meme(n,st);await f.pret(b,['Baleine bleue']);f.cam(1,540,960,0);await f.dos('Baleine bleue');await f.bte("son cœur peut peser\nautour de 180 kilos");await f.txt("22:14\nmoi : non, je vois pas",400,64);await f.vue();await f.att(3.0)
    await f.gros([]);await f.bte();await f.txt("03:07",880,120,True,True);await f.vue();await f.att(1.5);t=f.t
    await f.txt("LA BALEINE BLEUE",300,92);await f.gros([dict(n='Baleine bleue',l=300,y=190,holo=1)]);f.o['z']=1.1;f.o['x']=-54;f.o['y']=-96;f.cam(1,540,960,.25,sortie);await f.att(.5);await f.vue();await f.att(1.9);await f.txt("(je réveille tout l'appart)",310,60);await f.vue();await f.att(1.7)
    await f.finir([(ARIA,5.7,0,t-1.5,1.4,.05),(EGM,.95,t,f.t-t,1.0,.01)])
@meme
async def eiffel(b,n,st):
    f=Meme(n,st);await f.pret(b,['Tour Eiffel']);f.cam(1,540,960,0);await f.dos('Tour Eiffel');await f.bte("elle devait être démontée\nau bout de 20 ans");await f.txt("attends attends\nje l'ai sur le bout de la langue",400,62);await f.vue();await f.att(2.6)
    for k in '54321': await f.txt(k,385,150);await f.att(.85);(await f.vue()) if k=='3' else None
    t=f.t;await f.txt("temps écoulé",430,72);await f.flip();await f.att(.9);await f.bte();await f.txt("j'y suis allé trois fois",420,68);await f.vue();await f.att(2.4)
    await f.finir([(ROI,102.4-t,0,t,1.0,.1),(AASE,45.4,t,f.t-t,1.0,.05)])
@meme
async def calamar(b,n,st):
    f=Meme(n,st);await f.pret(b,['Calamar géant']);f.cam(1,540,960,0);await f.dos('Calamar géant');f.cam(1.06,540,1100,12,lambda p:p);await f.txt("trouve-la avant la musique",430,64)
    for i,q in enumerate(["ses yeux ont à peu près\nla taille d'un ballon de foot","il n'a été filmé vivant\ndans son milieu qu'en 2012","il aurait inspiré\nla légende du kraken"]):
        await f.bte(q);await f.vue();await f.att(3.7);await f.txt()
    t=f.t;await f.bte();await f.flip();f.cam(1.0,540,960,.3,sortie);await f.att(.3);await f.txt("trouvé à l'indice 1 : respect\nà l'indice 3 : comme moi",300,60);await f.att(3.0);await f.vue();await f.finir([(ROI,102.45-t,0,f.t,1.0,.15)])
F=dict(roi=108,egm=480,aase=20,m40=0.2,matin=0.5)
if os.path.exists('reperes.json'): F.update(json.load(open('reperes.json')))
if __name__=='__main__':
    a=[x for x in sys.argv[1:] if x!='-s'] or list(P);asyncio.run(lancer(P,a,'-s' in sys.argv))
