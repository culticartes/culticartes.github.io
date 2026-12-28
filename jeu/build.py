import re,shutil,os
s=open('src/index.html',encoding='utf-8').read()
def R(a,b,n=1):
    global s
    c=s.count(a)
    assert c==n,(c,a[:90]);s=s.replace(a,b)
def X(p,b,n=1):
    global s
    s,c=re.subn(p,lambda m:b,s,flags=re.S);assert c==n,(c,p[:90])
i=s.index('<title>CultiCartes</title>')
head='''<!doctype html>
<html lang="fr">
<head>
<meta charset="utf-8">
<meta http-equiv="Content-Security-Policy" content="default-src 'self'; script-src 'self' 'unsafe-inline'; style-src 'self' 'unsafe-inline'; img-src 'self' data: blob:; font-src 'self'; connect-src 'self'; object-src 'none'; base-uri 'self'; form-action 'self'">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>CultiCartes, le jeu de culture générale à collectionner</title>
<meta name="description" content="Devine un sujet en cinq indices et collectionne plus de 36 000 cartes. Un nouveau défi chaque jour, le même pour tout le monde. Gratuit, réservé aux 18 ans et plus.">
<link rel="canonical" href="https://culticartes.github.io/">
<meta property="og:type" content="website">
<meta property="og:locale" content="fr_BE">
<meta property="og:title" content="CultiCartes : devine en cinq indices">
<meta property="og:description" content="Trois sujets par jour, les mêmes pour tout le monde. Tu ferais mieux que tes amis ?">
<meta property="og:url" content="https://culticartes.github.io/">
<meta property="og:image" content="https://culticartes.github.io/partage.png">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#0C1018">
<link rel="icon" href="icones/icone-192.png" type="image/png">
<link rel="apple-touch-icon" href="icones/icone-180.png">
<link rel="manifest" href="manifest.webmanifest">
'''
pre=s[:i]
st=pre[pre.index('<style>'):pre.index('</style>')+8]
s=head+st+s[i+len('<title>CultiCartes</title>'):]
X(r'<meta name="claude:viewport-fit-sides"[^>]*>\n','');X(r'<meta name="claude:search"[^>]*>\n','')
a='<script type="application/ld+json">'
R(a,'''<style>#charge{position:fixed;inset:0;z-index:200;background:#0C1018;color:#fff;display:grid;place-items:center;text-align:center;font:600 18px Barlow,system-ui,sans-serif}#charge b{display:block;font:italic 800 44px "Barlow Condensed","Arial Narrow",sans-serif;text-transform:uppercase;margin-bottom:12px}#charge .att{list-style:none;margin:26px 0 0;padding:0 24px;min-height:190px}#charge .att li{opacity:0;animation:att .4s forwards;margin:9px 0;font-weight:400;font-size:19px}#charge .att .rep{font-weight:600;color:#FFD23F}@keyframes att{to{opacity:1}}#charge b span{background:#FFD23F;color:#0C1018;padding:0 .16em;border-radius:3px}</style>
</head>
<body>
<div id="charge" role="status"><div><b>Culti<span>Cartes</span></b>Chargement des cartes…</div></div>
<noscript><h1>CultiCartes</h1><p>Jeu gratuit de culture générale en français. Devine trois sujets par jour en cinq indices, puis collectionne plus de 36 000 cartes. Active JavaScript pour jouer. Réservé aux 18 ans et plus.</p><p><a href="/devinettes/">Devinettes de culture générale avec réponses</a></p></noscript>
<script src="config.js"></script>
'''+a)
R('"suggestedMinAge": 15','"suggestedMinAge": 18')
R("const ARTIFACT_URL = 'https://claude.ai/artifact/2wWSZozczAKX9tN3ExPNcs';","const ARTIFACT_URL = /^https?:/.test(location.protocol)?(location.origin+location.pathname).replace(/index\\.html$/,'').replace(/\\/$/,''):'';")
# contenus réglables
R("DATA.forEach(d=>{if(!d.img&&IMG3[d.id]){d.img=IMG3[d.id];d.cred=CRED3[d.id]||''}});","""DATA.forEach(d=>{if(!d.img&&IMG3[d.id]){d.img=IMG3[d.id];d.cred=CRED3[d.id]||''}});
/* Réglages de config.js : images et cartes masquées */
DATA.forEach(d=>{if(d.img&&((!SITE.imagesNonLibres&&/marque déposée|non libre/i.test(d.cred))||SITE.retirerImages.includes(d.id))){d.img=null;d.cred=''}});
const HORS=new Set(SITE.retirerCartes);if(!SITE.starsDuX)DATA.forEach(d=>{if(d.cat==='XS')HORS.add(d.id)});""")
R("const RETIRED=new Set(window.RETIRED||[]);","const RETIRED=new Set([...(window.RETIRED||[]),...HORS]);")
R("const QC_OUT=new Set();","const QC_OUT=new Set(HORS);")
R("const QC_FROM=Math.floor((Date.UTC(2026,11,10)-EPOCH)/864e5)+1;","const QC_FROM=0;")
# robots du marché annoncés comme tels
R("""'+esc(st.lead)+' <span class="who player">joueur</span>'""","""'+esc(st.lead)+' <span class="who">robot</span>'""",2)
R("""'+esc(st.leader)+' <span class="who player">joueur</span>'""","""'+esc(st.leader)+' <span class="who">robot</span>'""")
R("Mise en vente par ${L.player?'un joueur':esc(L.bot)}","Mise en vente par ${L.player?'un joueur':esc(L.bot)+' (robot)'}")
R("Demander une enchère : un collectionneur qui la possède la met en vente","Demander une enchère : un robot met la carte en vente")
R("Chaque joueur peut fixer une enchère maximale secrète : le prix monte automatiquement jusqu'à ce plafond. Dépasse-le pour mener. Tes orbes restent bloqués tant que tu mènes, et te sont rendus si un joueur te dépasse.","Les autres enchérisseurs sont des robots, chacun avec un plafond secret : le prix monte tout seul jusqu'à ce plafond. Dépasse-le pour mener. Tes orbes restent bloqués tant que tu mènes.",2)
# enregistrer un fichier hors de claude.ai
R("function save(){S.updatedAt","""function enregistrer(nom,data){
  const b=data instanceof Blob?data:new Blob([data],{type:'application/json'}),a=document.createElement('a'),u=URL.createObjectURL(b);
  a.href=u;a.download=nom;document.body.appendChild(a);a.click();a.remove();setTimeout(()=>URL.revokeObjectURL(u),4000);
}
function save(){S.updatedAt""")
R("const dl=window.claude&&window.claude.use?await window.claude.use('downloads'):null;if(!dl)throw 0;await dl.save({filename:'culticartes-'+normFull(d.name).replace(/ /g,'-')+'.png',data:blob});","enregistrer('culticartes-'+normFull(d.name).replace(/ /g,'-')+'.png',blob);")
R("const dl=window.claude&&window.claude.use?await window.claude.use('downloads'):null;if(!dl)throw 0;await dl.save({filename:file,data:blob});","enregistrer(file,blob);")
R("const dl=await claude.use('downloads');if(dl){await dl.save({filename:'culticartes-mes-donnees.json',data});return}","enregistrer('culticartes-sauvegarde.json',data);toast('Sauvegarde téléchargée','Garde ce fichier pour retrouver tes cartes');return")
# textes liés à claude.ai
R("Connecte-toi à claude.ai avec un accès contributeur pour la sauvegarder en ligne.","Elle ne suit pas sur tes autres appareils : télécharge une sauvegarde dans « Mes données », plus bas.")
R("Les classements entre joueurs demandent d'être connecté à claude.ai avec un accès au jeu. Ta progression reste enregistrée sur cet appareil.","Les classements entre joueurs arriveront avec les comptes. En attendant, compare-toi à tes amis avec un défi par lien.")
R("Les catégories <b>Sexe & séduction</b>, <b>Kamasutra</b> et <b>Interdit</b> parlent de sexualité, de crimes et de drogues.","Les catégories <b>Sexe & séduction</b>, <b>Kamasutra</b>, <b>Stars du X</b>, <b>Drogues</b> et <b>Interdit</b> parlent de sexualité, de crimes et de drogues.")
R("Sexe & séduction et Interdit : ${S.adult","Sexe & séduction, Kamasutra, Stars du X, Drogues et Interdit : ${S.adult")
# éditeur et pages légales
X(r"const EDITEUR=\{.*?\};\n","const EDITEUR={nom:SITE.editeur,email:SITE.email,maj:SITE.miseAJour,hebergeur:SITE.hebergeur};\n")
R("const LEGAL_V=2;","const LEGAL_V=3;")
R("const PAY_OPEN=false;","const PAY_OPEN=false;if(!SITE.boutique)for(const t of Object.values(COS))t.items=t.items.filter(x=>!x[2]);")
X(r"const DOCS=\{\nmentions:.*?\n\};\nfunction openDoc",open('docs.js',encoding='utf-8').read()+"function openDoc")
# âge : 18 ans, partout
X(r'    <fieldset class="opts"><legend class="small"><b>Ton âge</b></legend>.*?</fieldset>','''    <label class="chk"><input type="checkbox" id="gA"> <b>J'ai 18 ans ou plus.</b></label>''')
R("<p class=\"small\">Avant de jouer, quelques règles simples. Le jeu","<p class=\"small\">Le jeu est gratuit et réservé aux adultes : certaines cartes parlent de sexualité, de drogues et de crimes. Il")
R(' <button class="btn primary block" id="gOk" disabled>C\'est parti</button></div>`;',' <button class="btn primary block" id="gOk" disabled>C\'est parti</button><a class="small" style="text-align:center" href="https://fr.vikidia.org/">J\'ai moins de 18 ans : quitter le site</a><a class="small" style="text-align:center" href="/devinettes/">Devinettes de culture générale avec réponses</a></div>`;')
R(" Tu pourras apparaître au classement plus tard, si tu le souhaites, depuis ton profil.","")
R("m.querySelector('#gC').checked&&m.querySelector('input[name=age]:checked')","m.querySelector('#gC').checked&&m.querySelector('#gA').checked")
R("age:m.querySelector('input[name=age]:checked').value};if(S.consent.age==='parent')S.lbOpt=false;save()","age:'18'};save()")
# mes données : classement retiré, restauration ajoutée
X(r'''    <label class="switch"><input type="checkbox" id="lbOpt".*?</p>':''\}\n''',"")
R("CultiCartes ne garde que ta progression, et, si tu l'actives, ta place au classement.","CultiCartes garde ta progression dans ce navigateur, nulle part ailleurs.")
R('<button class="btn sm" id="dlData">Télécharger mes données</button>','<button class="btn sm" id="dlData">Télécharger ma sauvegarde</button><label class="btn sm" for="upData">Restaurer une sauvegarde</label><input type="file" id="upData" accept="application/json,.json" style="position:absolute;width:1px;height:1px;opacity:0">')
R("  const x=$('#delData');let arm=0;","""  const u=$('#upData');if(u)u.onchange=async()=>{
    try{
      const j=JSON.parse(await u.files[0].text()),p=j&&j.jeu==='CultiCartes'&&j.progression;
      if(!p||typeof p.cards!=='object'||/[<>]/.test(JSON.stringify(p)))throw 0;
      const cards={};for(const [id,c] of Object.entries(p.cards))if((BYID[id]||(window.LEGER&&/^Wd[0-9]+$/.test(id)))&&c&&c.n>0)cards[id]={n:Math.floor(+c.n)||1,h:Math.floor(+c.h)||0};
      const n=Object.assign(defState(),p,{cards,coins:Math.max(0,Math.floor(+p.coins)||0),consent:S.consent,pass:false,complet:1});
      localStorage.setItem(LS_KEY,JSON.stringify(n));location.reload();
    }catch(e){toast('Sauvegarde illisible','Choisis un fichier téléchargé depuis CultiCartes')}
  };
  const x=$('#delData');let arm=0;""")
R("Ta progression et ta sauvegarde en ligne ont été supprimées","Ta progression a été supprimée de ce navigateur")
X(r"    S=defState\(\);S\.v2=S\.v4=S\.v7=true;S\.intro=true;S\.consent=null;try\{localStorage\.removeItem\(LS_KEY\)\}catch\(e\)\{\}\n.*?consentGate\(\);","    save=()=>{};location.reload();")
R("S=defState();S.v2=true;S.intro=true;save();resetArm=0;toast('Progression remise à zéro');render();return","const garde={consent:S.consent,theme:S.theme};save=()=>{};try{localStorage.setItem(LS_KEY,JSON.stringify(Object.assign(defState(),garde,{v2:true,v4:true,v7:true,v14:true,v27:true,intro:true})))}catch(e){}location.reload();return")
# pas de messages de mise à jour pour un nouveau joueur
for m in ("toast('Nouveautés','Photos","toast('Nouveautés','Packs","toast('Nouveau nom","toast('Mise à jour"): R("setTimeout(()=>"+m,"S.consent&&setTimeout(()=>"+m)
R("""<input type="checkbox" id="gC"> J'accepte""","""<input type="checkbox" id="gC"> <span>J'accepte""")
R("""politique de confidentialité</button>.</label>""","""politique de confidentialité</button>.</span></label>""")
# demarrage : liste des noms adultes calculée une fois (36 000 x 36 000 comparaisons avant)
R("const NAMES = [...new Set(","const NOMS_ADULTES=new Set(DATA.filter(d=>ADULT.has(d.cat)).map(d=>d.name));\nconst NAMES = [...new Set(")
R("adult:DATA.some(d=>d.name===n&&ADULT.has(d.cat))","adult:NOMS_ADULTES.has(n)")
# v30 : arrivée rapide, défi par lien, défis passés, rappel
import hashlib
VV=lambda f:f+'?v='+hashlib.md5(open('src/'+f,'rb').read()).hexdigest()[:8]
R('<script src="encyclo.js"></script>\n<script src="encyclo2.js"></script>\n','<script>if(!window.LEGER)SUITE.forEach(u=>document.write(\'<script src="\'+u+\'"><\\/script>\'))</script>\n')
R('<script src="cols.js"></script><script src="fame.js"></script><script src="img3.js"></script><script src="cat2.js"></script><script src="cat3.js"></script>',''.join('<script src="%s"></script>'%VV(f) for f in('cols.js','fame.js','img3.js','cat2.js','cat3.js')))
R('<script src="config.js"></script>\n','<script src="config.js"></script>\n'+open('attente.html',encoding='utf-8').read().replace('@SUITE@','["%s","%s"]'%(VV('encyclo.js'),VV('encyclo2.js'))))
R("AWAY_GRACE = 3","AWAY_GRACE = 12")
R("document.addEventListener('visibilitychange',()=>{if(document.hidden&&cheatActive())cheatPenalty()});","let PARTI=0;document.addEventListener('visibilitychange',()=>{if(document.hidden){PARTI=Date.now();return}if(PARTI&&Date.now()-PARTI>AWAY_GRACE*1000&&cheatActive())cheatPenalty();else hideAway();PARTI=0});")
R("Quitter la page fait perdre la carte.</p>`;","Si tu quittes la page plus de ${AWAY_GRACE} secondes, la carte est perdue.</p>`;")
R("<li>Quitter la page pendant une question fait perdre la carte. Pas de triche !</li>","<li>Quitter la page plus de 12 secondes pendant une question fait perdre la carte. Pas de triche !</li>")
R("""    /* Une carte du jour déjà ouverte puis abandonnée (rechargement, fermeture) est perdue */
    if(cur&&cur.id===d.id){SES.round.rev=cur.rev;SES.round.wrong=cur.wrong;finishRound(false,'left');return}""","""    /* Une carte du jour ouverte puis quittée reprend avec un indice de plus */
    if(cur&&cur.id===d.id){SES.round.rev=Math.min(5,cur.rev+1);SES.round.wrong=cur.wrong||[];SES.round.msg='Tu avais quitté cette carte : tu la reprends avec un indice de plus.'}""")
X(r"""    <label class="chk"><input type="checkbox" id="gA">.*?</label>\n    <label class="chk"><input type="checkbox" id="gC">.*?</label>\n    <p class="small muted">Aucun cookie.*?</p>\n""","")
R('<h2 id="gT" style="font-size:26px">Bienvenue sur CultiCartes</h2>','<h2 id="gT" style="font-size:28px">${(h=>h?`Ton ami a fait ${h[1]}/15. Tu fais mieux ?`:/^#defi-/.test(location.hash)?"Un ami te défie !":"Trois sujets à deviner par jour")(location.hash.match(/^#j\\d+-(\\d{1,2})-/))}</h2><p>Cinq indices pour trouver. Chaque bonne réponse devient une carte de ta collection.</p>')
R("Il n'utilise ni publicité ni traceur, et ne garde que ce qui sert à jouer.</p>","Ni compte, ni publicité, ni cookie.</p>")
R('id="gOk" disabled>C\'est parti</button>','id="gOk">J\'ai 18 ans ou plus, je joue</button><p class="small muted" style="text-align:center">En jouant, tu acceptes les <button class="lnk" data-doc="cgu">conditions d\'utilisation</button>. Lis aussi la <button class="lnk" data-doc="privacy">politique de confidentialité</button> et la <button class="lnk" data-doc="cookies">page sur les cookies</button>.</p>')
X(r"  const ok=m\.querySelector\('#gOk'\),upd=.*?\n  m\.querySelectorAll\('input'\)\.forEach\(i=>i\.onchange=upd\);\n","  const ok=m.querySelector('#gOk');\n")
R("""<button class="btn primary" id="dl26">Enregistrer l'image</button>""","""<button class="btn primary" id="pt26" hidden>Partager</button><button class="btn" id="dl26">Enregistrer l'image</button>""")
R("  m.querySelector('#dl26').onclick","  const fi=new File([blob],file,{type:'image/png'}),pt=m.querySelector('#pt26');if(navigator.canShare&&navigator.canShare({files:[fi]})){pt.hidden=false;pt.onclick=()=>navigator.share({files:[fi]}).catch(()=>{})}\n  m.querySelector('#dl26').onclick")
R("marketTick();\ndailyGift();",open('v30.js',encoding='utf-8').read()+open('son.js',encoding='utf-8').read()+"\nmarketTick();\ndailyGift();")
# v31 : sauvegarde signee, un seul import, sons des packs
X(r"/\* Importer une sauvegarde téléchargée depuis « Mes données » \*/\nconst _bd14=bindData;\nbindData=function\(\)\{.*?\n\};\n","")
R("{exporte_le:new Date().toISOString(),jeu:'CultiCartes',progression:S}","await (p=>signer(JSON.stringify(p)).then(signature=>({exporte_le:new Date().toISOString(),jeu:'CultiCartes',signature,progression:p})))(JSON.parse(JSON.stringify(S)))")
R("const j=JSON.parse(await u.files[0].text()),p=j&&j.jeu==='CultiCartes'&&j.progression;","if(u.files[0].size>6e6)throw 0;const j=JSON.parse(await u.files[0].text()),p=j&&j.jeu==='CultiCartes'&&j.progression;if(p&&j.signature!==await signer(JSON.stringify(p))){toast('Sauvegarde refusée','Ce fichier a été modifié ou vient d\\'une ancienne version');u.value='';return}")
R("if(!p||typeof p.cards!=='object'||/[<>]/.test(JSON.stringify(p)))throw 0;","if(!p||typeof p.cards!=='object'||!saine(p))throw 0;")
R("function enregistrer(nom,data){","""/* Empreinte des sauvegardes : arrête les fichiers retouchés à la main. Le calcul est public, comme tout le code du jeu. */
async function signer(t){const k=await crypto.subtle.importKey('raw',new TextEncoder().encode('culticartes:sauvegarde:v1:pince-monseigneur'),{name:'HMAC',hash:'SHA-256'},false,['sign']);return [...new Uint8Array(await crypto.subtle.sign('HMAC',k,new TextEncoder().encode(t)))].map(b=>b.toString(16).padStart(2,'0')).join('')}
/* Une sauvegarde ne contient que des nombres, des booléens et du texte simple, avec la même forme que l'état du jeu */
function saine(p){
  const ok=(v,n)=>n<9&&(v===null||typeof v==='boolean'||(typeof v==='number'&&isFinite(v))||(typeof v==='string'&&v.length<400&&!/[<>"`]/.test(v))||(typeof v==='object'&&Object.keys(v).every(k=>!/[<>"'`&]|^__proto__$|^constructor$/.test(k)&&ok(v[k],n+1))));
  if(!ok(p,0))return false;const m=defState();
  return Object.keys(m).every(k=>!(k in p)||m[k]===null||p[k]===null||(typeof m[k]===typeof p[k]&&Array.isArray(m[k])===Array.isArray(p[k])));
}
function enregistrer(nom,data){""")
R("busy=true;bp.classList.add('shake');setTimeout(()=>{","busy=true;bp.classList.add('shake');SON.joue('secoue');setTimeout(()=>{SON.joue('dechire');")
R("const c=cards[+el.dataset.i];if('lm'","const c=cards[+el.dataset.i];SON.joue('carte',c.d.rar,c.holo);if('lm'")
R(' oncontextmenu="return false"','',s.count(' oncontextmenu="return false"'))
R("window.addEventListener('focus',hideAway);","window.addEventListener('focus',hideAway);\ndocument.addEventListener('contextmenu',e=>{if(e.target.closest&&e.target.closest('.clues'))e.preventDefault()});")
# boutique masquée
R("premPanel=function(){\n","premPanel=function(){\n  if(!SITE.boutique)return '';\n")
R("if(h){h.closest('.panel').insertAdjacentHTML('beforeend','<div class=\"row\"><span class=\"small grow\">Besoin","if(h&&SITE.boutique){h.closest('.panel').insertAdjacentHTML('beforeend','<div class=\"row\"><span class=\"small grow\">Besoin")
R("setTab('home');\ninitDb();\n</script>","setTab('home');\ninitDb();\ndocument.getElementById('charge').remove();\n</script>")
s=s.rstrip()+('' if s.rstrip().endswith('</html>') else '\n</body>\n</html>\n')
import base64
H=' '.join("'sha256-"+base64.b64encode(hashlib.sha256(x.encode()).digest()).decode()+"'" for x in re.findall(r'<script>(.*?)</script>',s,flags=re.S))
R("script-src 'self' 'unsafe-inline'","script-src 'self' "+H)
os.makedirs('dist',exist_ok=True)
open('dist/index.html','w',encoding='utf-8').write(s)
for f in os.listdir('src'):
    if f=='index.html':continue
    p='src/'+f
    (shutil.copytree(p,'dist/'+f,dirs_exist_ok=True) if os.path.isdir(p) else shutil.copy(p,'dist/'+f))
shutil.copytree('site','dist',dirs_exist_ok=True)
open('dist/sw.js','w').write(open('sw.js').read().replace('@V@',hashlib.md5(s.encode()).hexdigest()[:8]))
print('ok',len(s)); print([m for m in re.findall(r'.{40}claude\.ai.{40}',s)])
