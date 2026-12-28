"""Filme de vraies parties de CultiCartes. Voir ../README.md."""
import asyncio,base64,json,os,subprocess,sys,threading,http.server,wave,datetime,random
import numpy as np
from playwright.async_api import async_playwright
ICI=os.path.dirname(os.path.abspath(__file__));RAC=os.path.dirname(os.path.dirname(ICI));FPS=30;SR=44100;Z0=2.62136
class Q(http.server.SimpleHTTPRequestHandler):
    def __init__(s,*a,**k): super().__init__(*a,directory=RAC,**k)
    def log_message(s,*a): pass
def lisse(p): p=max(0,min(1,p));return p*p*(3-2*p)
def sortie(p): p=max(0,min(1,p));return 1-(1-p)**3
class Film:
    scene='scene.html'
    def __init__(s,nom,still=False,graine=1):
        s.nom=nom;s.t=0.;s.still=still;s.n=0;s.ev=[];s.r=random.Random(graine)
        s.o=dict(x=0,y=0,z=1,k=0,ca=0,ct='',cy=300,cs=1,cf=74,dx=540,dy=900,da=0,ds=1);s.anim=[];s.capfin=None;s.ff=None;s.vues=[]
    async def ouvrir(s,b,etat=None,avant=''):
        s.cx=await b.new_context(viewport={'width':1080,'height':1920},locale='fr-BE',timezone_id='Europe/Brussels',has_touch=True,service_workers='block')
        s.p=await s.cx.new_page();s.p.on('pageerror',lambda e:print('ERR',s.nom,str(e)[:200]))
        await s.cx.add_init_script("if(location.pathname.endsWith('/site/index.html')){try{localStorage.setItem('wikidex-v1',%s)}catch(e){}}"%json.dumps(json.dumps(etat)) if etat else '')
        await s.p.clock.install(time=datetime.datetime(2026,12,28,20,10))
        await s.p.goto(f'http://127.0.0.1:{PORT}/atelier/film/{s.scene}');await s.p.evaluate("document.fonts.load('800 74px H')")
        await s.p.evaluate("document.getElementById('jeu').src='/site/index.html'")
        for _ in range(100):
            await asyncio.sleep(.3);s.g=next((f for f in s.p.frames if f.url.endswith('/site/index.html')),None)
            if s.g and await s.g.evaluate("typeof BYID!=='undefined'&&document.readyState==='complete'"):break
        await asyncio.sleep(1.5)
        await s.g.evaluate("""()=>{const g=document.querySelector('.gate');if(g)g.remove();const j=SON.joue;window.__sons=[];SON.joue=(...a)=>{window.__sons.push(a)};
          document.head.insertAdjacentHTML('beforeend','<style>*{scrollbar-width:none!important;caret-color:#E5B05A}::-webkit-scrollbar{display:none!important}</style>')}""")
        if avant: await s.g.evaluate(avant)
        s.c=await s.cx.new_cdp_session(s.p)
        n=await s.p.evaluate('Date.now()');await s.p.clock.pause_at(n/1000+2)
        for _ in range(30): await s.p.evaluate('pas(100)');await s.p.clock.run_for(100)
        await s.g.evaluate('window.__sons=[]')
        if not s.still:
            s.ff=subprocess.Popen(['ffmpeg','-y','-v','error','-f','image2pipe','-framerate',str(FPS),'-c:v','mjpeg','-i','-','-c:v','libx264','-preset','veryfast','-crf','19','-pix_fmt','yuv420p',f'{s.nom}.tmp.mp4'],stdin=subprocess.PIPE)
    def vers(s,cle,val,d=.4,e=lisse): s.anim=[a for a in s.anim if a[0]!=cle];s.anim.append((cle,s.o[cle],val,s.t,d,e))
    def maj(s):
        for a in list(s.anim):
            k,v0,v1,t0,d,e=a;p=(s.t-t0)/d if d else 1;s.o[k]=v0+(v1-v0)*e(p)
            if p>=1:s.anim.remove(a)
        if s.capfin and s.t>=s.capfin:s.o['ca']=0;s.capfin=None
    async def image(s):
        s.maj();await s.p.evaluate('o=>{etat(o);pas(%f)}'%(1000/FPS),s.o)
        if s.ff:
            r=await s.c.send('Page.captureScreenshot',{'format':'jpeg','quality':92});s.ff.stdin.write(base64.b64decode(r['data']))
        await s.p.clock.run_for(33 if s.n%3 else 34);s.n+=1;s.t+=1/FPS
        for a in await s.g.evaluate('__sons.splice(0)'): s.ev.append((s.t,'jeu',a))
    async def att(s,d):
        for _ in range(max(1,round(d*FPS))): await s.image()
    async def avance(s,d):
        """Laisse finir les animations d'arrivée avant la première image."""
        for _ in range(int(d*30)): await s.p.evaluate('pas(33)');await s.p.clock.run_for(33)
        await s.g.evaluate('__sons.splice(0)')
    async def net(s):
        """Redessine les cartes retournées à la bonne résolution (sinon elles restent floues)."""
        await s.g.evaluate("document.querySelectorAll('.flip-inner').forEach(e=>{const d=e.style.display;e.style.display='none';void e.offsetHeight;e.style.display=d})")
    async def saut(s,d):
        """Coupe franche : le jeu avance de d secondes sans être filmé."""
        for _ in range(int(d*5)): await s.p.clock.run_for(200);await s.p.evaluate('pas(200)')
        for a in await s.g.evaluate('__sons.splice(0)'): pass
    def cap(s,txt,d=1.6,y=None,f=74):
        s.o['ct']=txt;s.o['ca']=1;s.o['cf']=f;s.capfin=s.t+d
        if y is not None:s.o['cy']=y
        s.o['cs']=.86;s.vers('cs',1,.16,sortie)
    async def rect(s,sel):
        return await s.g.evaluate("q=>{const e=typeof q==='string'?document.querySelector(q):q;const r=e.getBoundingClientRect();return [r.left,r.top,r.width,r.height]}",sel)
    def cam(s,z=1,cx=540,cy=960,d=.5,e=lisse):
        """Cadre : z = zoom, (cx,cy) = point de l'écran (px vidéo) placé au centre."""
        x=min(0,max(1080-1080*z,540-cx*z));y=min(170,max(1920-1920*z,960-cy*z))
        for k,v in(('z',z),('x',x),('y',y)):
            if d:s.vers(k,v,d,e)
            else:s.o[k]=v
    async def cadre(s,sel,z=1.3,vy=700,d=.5):
        x,y,w,h=await s.rect(sel);px=(x+w/2)*Z0;py=(y+h/2)*Z0;s.cam(z,px,py+(960-vy)/z,d)
    async def pose(s,d=.3,haut=175,bas=1285,z=None):
        """Place la partie sous les boutons du réseau et au-dessus du clavier, en réduisant un peu si besoin."""
        t,i=await s.g.evaluate("()=>{const q=s=>{const e=document.querySelector(s);return e?e.getBoundingClientRect():null},t=q('.rtimer,.timer'),i=q('#guessForm');return [t?t.top:0,i?i.bottom:0]}")
        z=z or max(.84,min(1.04,(bas-haut)/((i-t)*Z0)));y=min(haut-t*Z0*z+(60 if (i-t)*Z0*z<900 else 0),bas-i*Z0*z)
        for k,v in(('z',z),('x',(1080-1080*z)/2),('y',y)):
            if d:s.vers(k,v,d)
            else:s.o[k]=v
    async def plan(s,sel,z=1.3,vy=620,d=.25):
        """Gros plan sur un élément, calé à gauche."""
        x,y,w,h=await s.rect(sel)
        for k,v in(('z',z),('x',min(0,-x*Z0*z+50)),('y',vy-(y+h/2)*Z0*z)):
            if d:s.vers(k,v,d,sortie)
            else:s.o[k]=v
    async def doigt(s,sel,clic=True,dedans=(.5,.5)):
        x,y,w,h=await s.rect(sel);s.o['dx']=(x+w*dedans[0])*Z0*s.o['z']+s.o['x'];s.o['dy']=(y+h*dedans[1])*Z0*s.o['z']+s.o['y']
        s.o['ds']=1.35;s.vers('ds',.9,.1);s.vers('da',1,.08);await s.att(.12);s.ev.append((s.t,'tap',None))
        if clic: await s.g.evaluate("q=>{const e=document.querySelector(q);e.dispatchEvent(new PointerEvent('pointerdown',{bubbles:true,cancelable:true}));if(e.isConnected)e.click()}",sel)
        s.vers('da',0,.18);await s.att(.1)
    async def clavier(s,on=True,haut=200):
        """Ouvre le clavier et fait défiler la partie pour garder la saisie visible (haut = position des indices)."""
        s.vers('k',1 if on else 0,.28,sortie)
        if on: await s.g.evaluate("document.querySelector('#guessInput').focus({preventScroll:true})");await s.att(.14)
        await s.g.evaluate("on=>{stage.style.paddingBottom=on?'420px':''}",on);await s.defile(haut if on else None)
        await s.att(.3)
    async def defile(s,haut=200,sel='.clues'):
        if haut is None: await s.g.evaluate("stage.scrollTop=0");return
        await s.g.evaluate("([h,q])=>{const e=document.querySelector(q);stage.scrollTop+=e.getBoundingClientRect().top-h}",[haut/Z0,sel])
    async def tape(s,mot,cps=9,hes=()):
        for i,ch in enumerate(mot):
            await s.g.evaluate("c=>{const i=document.querySelector('#guessInput');i.focus({preventScroll:true});i.value+=c;i.dispatchEvent(new Event('input',{bubbles:true}))}",ch)
            await s.p.evaluate('c=>touche(c)',ch);s.ev.append((s.t,'key',None));k=max(2,round(FPS/cps*s.r.uniform(.7,1.35)))
            for j in range(k):
                if j==2: await s.p.evaluate('touche(null)')
                await s.image()
            if i in hes: await s.att(.35)
        await s.p.evaluate('touche(null)')
    async def efface(s,n,cps=16):
        for _ in range(n):
            await s.g.evaluate("()=>{const i=document.querySelector('#guessInput');i.value=i.value.slice(0,-1);i.dispatchEvent(new Event('input',{bubbles:true}))}")
            await s.p.evaluate("touche('del')");s.ev.append((s.t,'key',None))
            for _ in range(max(1,round(FPS/cps))): await s.image()
        await s.p.evaluate('touche(null)')
    async def valide(s,haut=200):
        await s.p.evaluate("touche('ok')");s.ev.append((s.t,'key',None));await s.att(.08)
        await s.g.evaluate("document.querySelector('#guessForm').requestSubmit()");await s.p.evaluate('touche(null)')
        if haut and await s.g.evaluate("!!document.querySelector('.clues')"): await s.defile(haut)
    async def vue(s,nom=''):
        await s.p.evaluate('o=>etat(o)',s.o);await s.p.screenshot(path=f'{s.nom}-{len(s.vues):02d}.jpg',type='jpeg',quality=80);s.vues.append(f'{s.nom}-{len(s.vues):02d}.jpg')
    async def fin(s):
        if s.still: await s.cx.close();return
        s.ff.stdin.close();s.ff.wait();N=int(s.t*SR);a=np.zeros(N+SR*4);r=np.random.default_rng(3);cache={}
        def add(t,x,g):
            i=int(t*SR);n=min(len(x),len(a)-i)
            if n>0:a[i:i+n]+=x[:n]*g
        for t,k,arg in s.ev:
            if k=='key':
                n=int(.045*SR);x=np.arange(n)/SR;f=r.uniform(.85,1.2);add(t,(np.sin(2*np.pi*190*f*x)*.7+np.convolve(r.standard_normal(n),np.ones(9)/9,'same')*1.3)*np.exp(-x*110),.16)
            elif k=='tap':
                n=int(.05*SR);x=np.arange(n)/SR;add(t,np.sin(2*np.pi*130*x)*np.exp(-x*90),.22)
            elif k=='tic':
                n=int(.03*SR);x=np.arange(n)/SR;add(t,np.sin(2*np.pi*1500*x)*np.exp(-x*220),.12)
            elif k=='jeu':
                c=json.dumps(arg)
                if c not in cache:
                    b64=await s.g.evaluate("""async a=>{const C=new OfflineAudioContext(1,44100*3.4,44100);SON.essai(C,...a);const b=await C.startRendering();const f=b.getChannelData(0),u=new Uint8Array(f.buffer);let q='';for(let i=0;i<u.length;i+=8192)q+=String.fromCharCode(...u.subarray(i,i+8192));return btoa(q)}""",arg)
                    cache[c]=np.frombuffer(base64.b64decode(b64),'<f4')
                add(t,cache[c],1.0)
        await s.cx.close();a=a[:N];m=np.abs(a).max() or 1;a=np.tanh(a/m*1.3)*.72;q=int(.06*SR);a[-q:]*=np.linspace(1,0,q)
        w=wave.open(f'{s.nom}.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR);w.writeframes((a*32767).astype('<i2').tobytes());w.close()
        subprocess.run(['ffmpeg','-y','-v','error','-i',f'{s.nom}.tmp.mp4','-i',f'{s.nom}.wav','-map','0:v','-map','1:a','-c:v','copy','-c:a','aac','-b:a','160k','-movflags','+faststart',f'{s.nom}.mp4'],check=True);os.remove(f'{s.nom}.tmp.mp4');os.remove(f'{s.nom}.wav')
        print(s.nom,round(s.t,1),'s',flush=True)
PORT=0
async def lancer(scenes,noms,still):
    global PORT
    srv=http.server.ThreadingHTTPServer(('127.0.0.1',0),Q);PORT=srv.server_address[1];threading.Thread(target=srv.serve_forever,daemon=True).start()
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
        for n in noms: await scenes[n](b,n,still)
        await b.close()
