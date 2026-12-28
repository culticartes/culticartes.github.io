"""v34 : thème « tapis de cartes », sons doux, débuts sans doublon, cadre des Légendaires, marché entre joueurs (marche.js).
À lancer une seule fois depuis la branche main, après v33."""
import re,os,hashlib,subprocess,sys
ici=os.path.dirname(os.path.abspath(__file__));s=open('index.html',encoding='utf-8').read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]);s=s.replace(a,b)
# thème
a=s.index('/* ===== v32 : album de vignettes');b=s.index('.stage .card.missed{opacity:1}',a)+len('.stage .card.missed{opacity:1}')
s=s[:a]+open(ici+'/v34.css',encoding='utf-8').read().rstrip()+s[b:]
s=re.sub(r'<html\b([^>]*)>',lambda m:'<html'+re.sub(r'\sdata-theme="[^"]*"','',m[1])+' data-theme="dark">',s,count=1)
s=s.replace('#2A3CF0','#1B322F')
r("function applyTheme(){const r=document.documentElement;if(S.theme==='auto')r.removeAttribute('data-theme');else r.setAttribute('data-theme',S.theme)}","function applyTheme(){document.documentElement.setAttribute('data-theme',S.theme==='light'?'light':'dark')}")
r("const isDarkNow=()=>S.theme==='dark'||(S.theme==='auto'&&matchMedia('(prefers-color-scheme: dark)').matches);","const isDarkNow=()=>S.theme!=='light';")
r("[['auto','Automatique'],['light','Clair'],['dark','Sombre']]","[['dark','Nuit'],['light','Jour']]")
r("S.theme=S.theme||'auto';","S.theme=S.theme==='light'?'light':'dark';")
r('class="eyebrow" style="color:#fff"','class="eyebrow" style="color:inherit"')
# tirages
r("bronze:{name:'Pack Bronze',n:3,W:{c:72,r:23,e:4.5,l:.5,m:0}","bronze:{name:'Pack Bronze',n:3,W:{c:74,r:22,e:3.8,l:.2,m:0}")
r("n:4,W:{c:52,r:32,e:12,l:3.5,m:.5}","n:4,W:{c:55,r:34,e:10,l:.9,m:.1}")
r("n:5,W:{c:28,r:38,e:24,l:8,m:2}","n:5,W:{c:30,r:42,e:24.5,l:3,m:.5}")
r("PACKS.col={name:'Pack Collection',n:3,W:{c:62,r:27,e:9,l:2,m:0}","PACKS.col={name:'Pack Collection',n:3,W:{c:63,r:28,e:8.2,l:.8,m:0}")
r("    if(mine.length&&Math.random()<DUP_P[rar])pool=mine;else if(fresh.length&&Math.random()<.35)pool=fresh;",
"""    /* Pas de doublon avant 150 cartes différentes, puis de plus en plus jusqu'à 600. Jamais en Légendaire ou Mythique tant qu'il en manque. */
    if(fresh.length){const p='lm'.includes(rar)?0:DUP_P[rar]*2*Math.min(1,Math.max(0,(eues-150)/450));pool=mine.length&&Math.random()<p?mine:fresh}""")
r("  const P=PACKS[type],out=[];\n  for(let i=0;i<P.n;i++){\n    const last","  const P=PACKS[type],out=[],eues=Object.keys(S.cards).length;\n  for(let i=0;i<P.n;i++){\n    const last")
# sons
r("sortie.gain.value=.5;const k=c.createDynamicsCompressor();sortie.connect(k);k.connect(c.destination)","sortie.gain.value=.5;const k=c.createDynamicsCompressor(),d=c.createBiquadFilter();d.type='lowpass';d.frequency.value=3200;d.Q.value=.4;sortie.connect(d);d.connect(k);k.connect(c.destination)")
r("a[i]=(Math.random()*2-1)*(.55+.45*Math.sign(Math.sin(i/90+Math.sin(i/700)*4)));","a[i]=Math.random()*2-1;")
r("    secoue(){for(let i=0;i<4;i++)souffle(i*.14,.1,.6,1800,2600,1.4)},\n    dechire(){souffle(0,.5,.55,900,5200,.8);note(110,.36,.4,.3,'sine')},",
"""    /* Deux petits coups feutrés, puis le papier s'ouvre et deux notes rondes */
    secoue(){[0,.26].forEach(t=>note(150,t,.16,.2,'sine').frequency.exponentialRampToValueAtTime(95,cx.currentTime+t+.14))},
    dechire(){souffle(0,.3,.07,700,1500,.5);note(261.63,.1,.55,.13,'sine');note(392,.19,.7,.12,'sine')},""")
a=s.index("      souffle(0,.12,.14,2600,900,1.2);const t=.16;");b=s.index("\n    },\n    fin(bien)",a)
s=s[:a]+"""      /* Une note par carte, plus d'accords quand elle est rare. Rien d'aigu ni de strident. */
      const t=.05,D=[261.63,329.63,392,493.88,523.25,659.25];
      if(r==='c')note(D[0],t,.22,.12,'sine');
      else if(r==='r')[0,2].forEach((k,i)=>note(D[k],t+i*.09,.4,.14,'sine'));
      else if(r==='e')[0,1,2,4].forEach((k,i)=>note(D[k],t+i*.09,.6,.15,'sine'));
      else{[0,1,2,3,5].forEach((k,i)=>note(D[k],t+i*.11,1.1,.15,'sine'));[0,1,2,3].forEach(k=>note(D[k]/2,t+.62,r==='m'?2.6:1.9,.13,'triangle'))}
      if(brille)[4,5].forEach((k,i)=>note(D[k],t+.3+i*.09,.7,.06,'sine'));"""+s[b:]
# marché : les annonces des joueurs en premier
r("list.sort((a,b)=>(!!S.mbids[b.key]-!!S.mbids[a.key])||a.ends-b.ends);","list.sort((a,b)=>(!!S.mbids[b.key]-!!S.mbids[a.key])||(!!b.player-!!a.player)||a.ends-b.ends);")
if 'src="marche.js' not in s:s=re.sub(r'(<script src="comptes\.js[^"]*"></script>)',r'\1\n<script src="marche.js"></script>',s)
s=re.sub(r'src="marche\.js[^"]*"','src="marche.js?v='+hashlib.sha256(open('marche.js','rb').read()).hexdigest()[:8]+'"',s)
open('index.html','w',encoding='utf-8').write(s)
# pages annexes
for d,_,fs in os.walk('.'):
    if '.git' in d:continue
    for f in fs:
        if not f.endswith(('.html','.webmanifest')) or (d=='.' and f=='index.html'):continue
        p=os.path.join(d,f);t=open(p,encoding='utf-8').read();o=t
        t=t.replace('#2A3CF0','#1B322F').replace('#FFD23F','#E3B15C').replace('color:#fff','color:#DDE7DC').replace('#ffffff52','#42665F').replace('background:#0C1018','background:#264440').replace('#9AA4B8','#B4C6BD').replace('/fonts/DelaGothicOne.woff2','/fonts/Sansita-800.woff2').replace('font:400 clamp(29px,7vw,46px)/1.12 D','font:800 clamp(32px,7vw,50px)/1.1 D').replace('font:400 21px/1.25 D','font:800 23px/1.25 D').replace('border-radius:99px','border-radius:13px')
        if t!=o:open(p,'w',encoding='utf-8').write(t)
subprocess.check_call([sys.executable,ici+'/v33.py'])
