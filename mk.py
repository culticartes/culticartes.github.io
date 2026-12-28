import os,asyncio,json,subprocess,sys,base64,numpy as np,wave
from playwright.async_api import async_playwright
SP=json.load(open('spec.json'));import glob,random
W=[f[2:-4] for f in sorted(glob.glob('c/*.png'))];W=[w for w in W if w not in('S67','S28','K16','H31','Y45')];random.Random(5).shuffle(W);W=W[:36]
SR=44100
def audio(sp,T,out,seed):
    r=np.random.default_rng(seed);N=int(T*SR);a=np.zeros(N+SR);bpm=[124,118,128,132,112,120,126,122][seed%8];b=60/bpm
    def add(t,s,g=1):
        i=int(t*SR);n=min(len(s),len(a)-i)
        if n>0:a[i:i+n]+=s[:n]*g
    x=np.arange(int(.3*SR))/SR;kick=np.sin(2*np.pi*(45*x+30*(1-np.exp(-x*28))))*np.exp(-x*11)
    x2=np.arange(int(.05*SR))/SR;hat=np.diff(r.standard_normal(len(x2)+1))*np.exp(-x2*90)
    x3=np.arange(int(.16*SR))/SR;clap=r.standard_normal(len(x3))*np.exp(-x3*26)
    root=[43.65,49,41.2,46.25][seed%4]*1.0;pat=[0,0,3,0,7,0,5,3]
    k=0;t=0
    while t<T:
        add(t,kick,.75)
        if k%2:add(t,clap,.16)
        add(t+b/2,hat,.13);add(t+b/4,hat,.05);add(t+3*b/4,hat,.05)
        for h in(0,.5):
            f=root*2*2**(pat[(2*k+int(h*2))%8]/12);y=np.arange(int(b*.42*SR))/SR;add(t+h*b,np.tanh(2*np.sin(2*np.pi*f*y))*np.exp(-y*5),.2)
        k+=1;t+=b
    o=0
    for s in sp:
        y=np.arange(int(.22*SR))/SR;add(max(0,o-.12),r.standard_normal(len(y))*np.sin(np.pi*y/.22)**2,.1)
        if s.get('s'):
            y=np.arange(int(.5*SR))/SR;fs=(660,990) if s['s']=='Vrai' else (155,110)
            for j,f in enumerate(fs):add(o+s['d']*.5+j*.09,np.sign(np.sin(2*np.pi*f*y))*np.exp(-y*8) if s['s']!='Vrai' else np.sin(2*np.pi*f*y)*np.exp(-y*7),.16)
        o+=s['d']
    a=np.tanh(a[:N]*1.1);a[-int(.15*SR):]*=np.linspace(1,0,int(.15*SR));a=(a/np.abs(a).max()*.8*32767).astype('<i2')
    w=wave.open(out,'wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR);w.writeframes(a.tobytes());w.close()
async def main(names,still):
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--allow-file-access-from-files'])
    for n in names:
        sp=SP[n];g=await b.new_page(viewport={'width':1080,'height':1920});await g.goto('file://'+os.getcwd()+'/v.html');T=await g.evaluate('([a,b])=>init(a,b)',[sp,W])
        if still:
            o=0
            for i,s in enumerate(sp):
                await g.evaluate(f'draw({o+s["d"]*.85})');await g.screenshot(path=f's/{n}-{i}.jpg',type='jpeg',quality=70);o+=s['d']
        else:
            audio(sp,T,n+'.wav',int(n[:2]));c=await g.context.new_cdp_session(g)
            f=subprocess.Popen(['ffmpeg','-y','-v','error','-f','image2pipe','-framerate','30','-c:v','mjpeg','-i','-','-i',n+'.wav','-c:v','libx264','-preset','veryfast','-crf','20','-pix_fmt','yuv420p','-c:a','aac','-b:a','128k','-shortest','-movflags','+faststart',n+'.mp4'],stdin=subprocess.PIPE)
            for k in range(int(T*30)):
                await g.evaluate(f'draw({k/30})');r=await c.send('Page.captureScreenshot',{'format':'jpeg','quality':90});f.stdin.write(base64.b64decode(r['data']))
            f.stdin.close();f.wait();print(n,round(T,1),flush=True)
        await g.close()
    await b.close()
st='-s' in sys.argv;asyncio.run(main([a for a in sys.argv[1:] if a!='-s'] or list(SP),st))
