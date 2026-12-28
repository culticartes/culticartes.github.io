"""v32, à lancer depuis le dossier du site (branche main) : python3 ../atelier/jeu/v32.py
Fin de partie, compteur complet, règle unique du temps, thème « album de vignettes ». Recalcule ensuite les empreintes de la CSP."""
import re,hashlib,base64,os
ICI=os.path.dirname(os.path.abspath(__file__))
s=open('index.html',encoding='utf-8').read()
def R(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:100]);s=s.replace(a,b)
# thème
i=s.index('</style>',s.index('#themeBtn{min-width:36px'));s=s[:i]+open(ICI+'/v32.css',encoding='utf-8').read()+s[i:]
R('<meta name="theme-color" content="#0C1018">','<meta name="theme-color" content="#2A3CF0">')
R('z-index:200;background:#0C1018','z-index:200;background:#2A3CF0')
R("function setTab(t){TAB=t;","function setTab(t){TAB=t;document.body.dataset.t=t;{const m=document.querySelector('meta[name=theme-color]');if(m)m.content=getComputedStyle(document.body).getPropertyValue('--fond').trim()||'#2A3CF0'}")
# couleur du sujet
R("const _fr31=finishRound;","""/* v32 : la partie prend la couleur du sujet */
const teinte32=d=>{[...stage.classList].filter(c=>c.startsWith('cat-')).forEach(c=>stage.classList.remove(c));if(d)stage.classList.add('cat-'+d.cat)};
const _rr32=renderRound;renderRound=function(f){teinte32(SES&&SES.round&&SES.round.d);_rr32(f)};
const _es32=endSession;endSession=function(){teinte32();_es32();stage.scrollTop=0};
const _op32=openPackType;openPackType=function(t){teinte32();_op32(t)};
const _cs32=closeStage;closeStage=function(){teinte32();_cs32()};
const _fr31=finishRound;""")
# compteur : les cartes de l'encyclopédie comptent dès la première visite, avant leur chargement
RESTE=int(os.environ['RESTE'])
R("const total = ()=>visible().length;","/* À la première visite, l'encyclopédie se charge après la partie : ses cartes sont déjà comptées ici */\nconst total = ()=>visible().length+(window.LEGER?%d:0);"%RESTE)
# une seule règle de temps
R("const CLUE_TIME = 20000, AWAY_GRACE","const CLUE_TIME = 30000, AWAY_GRACE")
R("Tu as 20 secondes par indice.","Tu as 30 secondes par indice.")
R("function clueTime(){return SES&&SES.mode==='free'?20000:30000*(S.slow?2:1)}","function clueTime(){return CLUE_TIME*(S.slow?2:1)}")
R("Temps de réponse doublé (60 s par indice au défi du jour et en duel ; le mode libre reste à 20 s)","Temps de réponse doublé (60 s par indice)")
# fin de partie
R("if(sh){sh.textContent='Défier un ami avec mon score';sh.closest('.panel').insertAdjacentHTML('afterbegin',duel30(pts))}","""if(sh){sh.textContent=pts?'Défier un ami avec mon score':'Défier un ami';sh.closest('.panel').insertAdjacentHTML('afterbegin',duel30(pts));
      const np=packCount();if(np){sh.classList.remove('primary');sh.insertAdjacentHTML('beforebegin',`<button class="btn primary" id="packs32">${np>1?'Ouvre tes '+np+' packs':'Ouvre ton pack'}</button>`);
        $('#packs32').onclick=()=>{closeStage();setTab('packs');openPackType(PACK_ORDER.find(k=>S.inv[k]>0))}}}""")
R("En attendant, essaie le mode libre ou ouvre tes packs.","En attendant, ouvre tes packs pour agrandir ton album.")
R("+1 booster · +250 orbes","+1 Pack Argent · +250 orbes")
R('ou le bouton « Indice suivant »','ou le bouton «\u00a0Indice suivant\u00a0»')
# pages de devinettes, au même style (dev.py applique la même fonction)
import glob
def page32(t):
    for a,b in [('body{margin:0;background:#0C1018;color:#E9EDF5;font:400 18px/1.55 B,','@font-face{font-family:D;font-weight:400 900;font-display:swap;src:url(/fonts/DelaGothicOne.woff2)}@font-face{font-family:H;font-weight:100 900;font-display:swap;src:url(/fonts/HankenGrotesk.woff2)}body{margin:0;background:#2A3CF0;color:#fff;font:400 18px/1.55 H,'),
      ('h1{font:italic 800 clamp(38px,9vw,60px)/1 C;text-transform:uppercase','h1{font:400 clamp(29px,7vw,46px)/1.12 D'),
      ('font:700 21px/1 C;text-transform:uppercase;padding:16px 24px;border-radius:10px','font:700 19px/1 H;padding:17px 26px;border-radius:99px'),
      ('#2B3346','#ffffff52'),('h2{font:700 26px/1.15 C','h2{font:400 21px/1.25 D'),('.ap{background:#1F33E6','.ap{background:#0C1018')]:
        t=t.replace(a,b)
    return t
for f in glob.glob('devinettes/**/index.html',recursive=True)+['jeux-quotidiens/index.html','404.html']:
    t=open(f,encoding='utf-8').read();u=page32(t).replace('place-items:center;background:#0C1018','place-items:center;background:#2A3CF0');assert u!=t,f;open(f,'w',encoding='utf-8').write(u)
f='sw.js';t=open(f).read();t=re.sub(r"const C='cc-[0-9a-f]+'","const C='cc-"+hashlib.sha256(s.encode()).hexdigest()[:8]+"'",t);open(f,'w').write(t)
f='manifest.webmanifest';t=open(f).read().replace('#0C1018','#2A3CF0');open(f,'w').write(t)
# empreintes
hs=[]
for m in re.finditer(r'<script(?![^>]*\bsrc=)[^>]*>(.*?)</script>',s,re.S):hs.append("'sha256-"+base64.b64encode(hashlib.sha256(m.group(1).encode()).digest()).decode()+"'")
a=re.search(r"script-src 'self'((?: 'sha256-[^']+')+)",s);print(len(a.group(1).split()),'empreintes ->',len(hs));s=s.replace(a.group(0),"script-src 'self' "+' '.join(hs))
open('index.html','w',encoding='utf-8').write(s)
