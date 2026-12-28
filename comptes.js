/* Comptes de CultiCartes : facultatifs. Sans compte, on joue en invité et la progression reste dans le navigateur.
   Avec un compte, la progression est copiée dans Firestore (Google Firebase) et suit le joueur sur ses appareils.
   Tout reste invisible tant que SITE.comptes (config.js) est vide. La clé Firebase d'un site web est publique : ce sont
   les règles de la base (firestore.rules, branche atelier) qui protègent les données. */
(()=>{
const C=window.SITE&&SITE.comptes;if(!C||!C.cle||!C.projet)return;
const AUTH=(C.essai?C.essai.auth+'/':'https://')+'identitytoolkit.googleapis.com/v1/accounts:',JETON=(C.essai?C.essai.auth+'/':'https://')+'securetoken.googleapis.com/v1/token';
const RACINE=(C.essai?C.essai.base:'https://firestore.googleapis.com')+'/v1/',DOCU=`projects/${C.projet}/databases/(default)/documents`;
const CLE='cc-compte',ATTENTE=60000;
/* Session : uid, email, jeton de renouvellement, version distante connue (vu) et date locale déjà envoyée (maj) */
let X=null;try{X=JSON.parse(localStorage.getItem(CLE)||'null')}catch(e){}
let etat=X?'attente':'invite',quandOk=0,envoi=null,minuteur=0,dernier=0,aRecharger=false;
const garder=()=>{try{X?localStorage.setItem(CLE,JSON.stringify(X)):localStorage.removeItem(CLE)}catch(e){}};
class Erreur extends Error{constructor(code,statut){super(code);this.code=code;this.statut=statut}}
async function appel(url,o){
  let r;try{r=await fetch(url,o)}catch(e){throw new Erreur('RESEAU',0)}
  const j=await r.json().catch(()=>({}));
  if(!r.ok){const e=j.error||{};throw new Erreur(String((e.status&&e.status!=='INVALID_ARGUMENT'&&e.status)||e.message||r.status),r.status)}
  return j}
const auth=(m,b)=>appel(AUTH+m+'?key='+encodeURIComponent(C.cle),{method:'POST',headers:{'Content-Type':'application/json','X-Firebase-Locale':'fr'},body:JSON.stringify(b)});
function ouvrir(j){X={uid:j.localId,email:j.email,jeton:j.idToken,fin:Date.now()+(+j.expiresIn-120)*1000,suite:j.refreshToken};garder()}
const renouveler=suite=>appel(JETON+'?key='+encodeURIComponent(C.cle),{method:'POST',headers:{'Content-Type':'application/x-www-form-urlencoded'},body:'grant_type=refresh_token&refresh_token='+encodeURIComponent(suite)});
async function jeton(){
  if(Date.now()<X.fin)return X.jeton;
  let j;try{j=await renouveler(X.suite)}
  catch(e){if(e.statut===400||e.statut===403)throw new Erreur('RECONNEXION',401);throw e}
  X.jeton=j.id_token;X.suite=j.refresh_token;X.fin=Date.now()+(+j.expires_in-120)*1000;garder();return X.jeton}
async function doc(methode,corps,vite){
  return appel(RACINE+DOCU+(corps?':commit':'/saves/'+X.uid),{method:methode,keepalive:!!vite,headers:{Authorization:'Bearer '+await jeton(),...(corps?{'Content-Type':'application/json'}:{})},body:corps&&JSON.stringify(corps)})}

/* ---------- Lecture et écriture ---------- */
async function lire(){
  let d;try{d=await doc('GET')}catch(e){if(e.statut===404)return null;throw e}
  const p=JSON.parse(d.fields.json.stringValue);
  if(!p||typeof p.cards!=='object'||!saine(p))throw new Erreur('ILLISIBLE',0);
  return{p,vu:d.updateTime}}
async function ecrire(vite){
  const json=JSON.stringify(Object.assign({},S,{compte:X.uid})),maj=S.updatedAt||Date.now();
  if(json.length>880000)throw new Erreur('TROP_GROS',0);
  if(vite&&json.length>60000)vite=false;
  /* La condition refuse l'écriture si un autre appareil est passé entre-temps */
  const d=await doc('POST',{writes:[{update:{name:DOCU+'/saves/'+X.uid,fields:{json:{stringValue:json},maj:{integerValue:String(maj)}}},currentDocument:X.vu?{updateTime:X.vu}:{exists:false}}]},vite);
  X.vu=d.writeResults[0].updateTime||d.commitTime;X.maj=maj;garder();dernier=Date.now()}

/* Deux progressions pour un même joueur : on ne perd aucune carte, et on garde le meilleur des deux */
function fusion(a,b){
  const [vieux,neuf]=(a.updatedAt||0)>(b.updatedAt||0)?[b,a]:[a,b],r=Object.assign({},vieux,neuf),mx=(x,y)=>Math.max(+x||0,+y||0);
  r.cards=Object.assign({},vieux.cards);
  for(const [id,c] of Object.entries(neuf.cards||{})){const v=r.cards[id];r.cards[id]=v?Object.assign({},v,c,{n:mx(v.n,c.n),h:mx(v.h,c.h)}):c}
  for(const k of ['badges','sets','bought','arch','paidIds'])if(vieux[k]||neuf[k])r[k]=Object.assign({},vieux[k],neuf[k]);
  r.daily=Object.assign({},vieux.daily);
  for(const [j,d] of Object.entries(neuf.daily||{})){const v=r.daily[j];if(!v||(d.res||[]).length>=(v.res||[]).length)r.daily[j]=d}
  for(const k of ['coins','xp','lvl','points','packs','duels','chronoBest','sold','earned','auctionsWon','freeWins'])if(k in r)r[k]=mx(vieux[k],neuf[k]);
  for(const k of ['stats','inv']){r[k]={};for(const n of new Set([...Object.keys(vieux[k]||{}),...Object.keys(neuf[k]||{})])){const x=(vieux[k]||{})[n],y=(neuf[k]||{})[n];r[k][n]=typeof (y===undefined?x:y)==='number'?mx(x,y):(y===undefined?x:y)}}
  /* Marché : on garde toutes les ventes, toutes les mises et les identités qui vont avec */
  r.mbids=Object.assign({},vieux.mbids,neuf.mbids);
  const ventes={};for(const L of [...(vieux.myAuc||[]),...(neuf.myAuc||[])])if(!ventes[L.id]||L.status!=='open')ventes[L.id]=L;
  r.myAuc=Object.values(ventes).sort((x,y)=>y.starts-x.starts).slice(0,60);
  if(vieux.mk||neuf.mk)r.mk={cur:(neuf.mk||vieux.mk).cur,id:Object.assign({},vieux.mk&&vieux.mk.id,neuf.mk&&neuf.mk.id)};
  const s1=vieux.streak||{},s2=neuf.streak||{};r.streak=Object.assign({},(s1.last||0)>(s2.last||0)?s1:s2);r.streak.best=mx(s1.best,s2.best);
  r.updatedAt=Date.now();return r}

/* Installe une progression venue du compte. La page se recharge pour repartir d'un état propre. */
function installer(p,vu,titre){
  const n=Object.assign(defState(),p,{compte:X.uid,consent:S.consent||p.consent,theme:S.theme,complet:1});
  X.vu=vu;X.maj=n.updatedAt||0;garder();
  save=()=>{};try{localStorage.setItem(LS_KEY,JSON.stringify(n));if(titre)sessionStorage.setItem('cc-mot',titre)}catch(e){}
  location.reload()}
const libre=()=>stage.hidden;

async function synchro(o={}){
  if(!X)return;
  if(envoi)return envoi;
  envoi=(async()=>{
    try{
      const amoi=S.compte===X.uid,change=amoi&&(S.updatedAt||0)>(X.maj||0);
      if(o.tirer||!amoi||!X.vu){
        const d=await lire();
        if(!d){S.compte=X.uid;X.vu=null;await ecrire();try{localStorage.setItem(LS_KEY,JSON.stringify(S))}catch(e){}}
        else if(!amoi){
          /* Progression d'invité : on l'ajoute au compte. Données effacées, abîmées ou d'un autre compte : le compte prime. */
          const invite=!S.compte&&!o.demarrage&&(S.stats.played>0||Object.keys(S.cards).length>0);
          if(!libre()){aRecharger=true;etat='attente';return}
          if(invite){const f=fusion(d.p,S);S=Object.assign(S,f,{compte:X.uid});X.vu=d.vu;await ecrire();installer(S,X.vu,'Ta partie d’invité a rejoint ton compte')}
          else installer(d.p,d.vu,'Ta collection est de retour');
          return}
        else if(d.vu!==X.vu){
          if(!libre()){aRecharger=true;return}
          if(change){const f=fusion(d.p,S);Object.assign(S,f,{compte:X.uid});X.vu=d.vu;await ecrire();installer(S,X.vu)}
          else installer(d.p,d.vu);
          return}
        else if(change)await ecrire()}
      else if(change)await ecrire(o.vite);
      etat='ok';quandOk=Date.now()}
    catch(e){
      /* Un autre appareil a écrit entre-temps : on relit puis on fusionne */
      if(/FAILED_PRECONDITION|ALREADY_EXISTS|ABORTED/.test(e.code)&&!o.tirer){envoi=null;return synchro({tirer:true})}
      etat=e.code==='RESEAU'?'horsligne':e.code==='RECONNEXION'?'reconnexion':'erreur';if(o.dire)throw e}
  })().finally(()=>{envoi=null;peindre()});
  return envoi}
function programmer(){if(!X)return;clearTimeout(minuteur);minuteur=setTimeout(()=>synchro(),Math.max(5000,ATTENTE-(Date.now()-dernier)))}
const _save=save;save=function(){_save();programmer()};
document.addEventListener('visibilitychange',()=>{if(!X)return;if(document.hidden){if(S.compte===X.uid&&(S.updatedAt||0)>(X.maj||0)&&Date.now()<X.fin){clearTimeout(minuteur);synchro({vite:true})}}else if(Date.now()-quandOk>30000)synchro({tirer:true})});
addEventListener('online',()=>X&&synchro({tirer:true}));
const _fermer=closeStage;closeStage=function(){_fermer();if(aRecharger){aRecharger=false;synchro({tirer:true})}};

/* ---------- Écrans ---------- */
const MOTS={RESEAU:'Pas de connexion. Réessaie dans un instant.',EMAIL_EXISTS:'Un compte existe déjà avec cette adresse. Connecte-toi.',INVALID_EMAIL:'Cette adresse e-mail n’est pas valable.',WEAK_PASSWORD:'Choisis un mot de passe d’au moins 8 caractères.',INVALID_LOGIN_CREDENTIALS:'Adresse ou mot de passe incorrect.',INVALID_PASSWORD:'Adresse ou mot de passe incorrect.',EMAIL_NOT_FOUND:'Adresse ou mot de passe incorrect.',USER_DISABLED:'Ce compte est bloqué. Écris à '+SITE.email+'.',TOO_MANY_ATTEMPTS_TRY_LATER:'Trop d’essais. Attends quelques minutes.',ILLISIBLE:'La sauvegarde de ton compte est illisible. Écris à '+SITE.email+'.',TROP_GROS:'Ta collection est trop grande pour être envoyée. Écris à '+SITE.email+'.'};
const mot=e=>MOTS[String(e.code||'').split(' ')[0]]||'Ça n’a pas marché. Réessaie dans un instant.';
const CSS=document.createElement('style');CSS.textContent=`.cpt form{display:grid;gap:12px}.cpt label{display:grid;gap:5px;font-weight:600;font-size:15px}.cpt input{width:100%;min-height:50px;padding:10px 14px;font:500 17px var(--f-body);color:var(--ink);background:var(--surface);border:2px solid var(--line);border-radius:16px}.cpt input:focus{border-color:var(--ink);outline:3px solid var(--hi)}.cpt .mdp{position:relative}.cpt .mdp button{position:absolute;right:6px;top:5px;min-height:40px;padding:0 12px;border:0;background:none;color:var(--accent);font:700 14px var(--f-body);cursor:pointer}.cpt .mdp input{padding-right:88px}.cpt .err{color:var(--bad);font-weight:600;margin:0}.cpt .err:empty{display:none}.cpt h2{font-size:25px}`;document.head.appendChild(CSS);

function fenetre(mode='creer'){
  document.querySelector('.modal.cpt')?.remove();
  const m=document.createElement('div');m.className='modal cpt';document.body.appendChild(m);const avant=document.activeElement;
  const fin=()=>{m.remove();avant&&avant.focus&&avant.focus()};m.onclick=e=>{if(e.target===m)fin()};m.onkeydown=e=>{if(e.key==='Escape')fin()};
  const T={creer:['Crée ton compte','Ta collection te suit sur ton téléphone et ton ordinateur. Ce que tu as déjà gagné est gardé.','Créer mon compte'],entrer:['Content de te revoir','Connecte-toi pour retrouver ta collection. Si tu as joué en invité ici, tes cartes s’y ajoutent.','Me connecter'],oubli:['Mot de passe oublié','Reçois un lien par e-mail pour en choisir un nouveau.','Envoyer le lien'],effacer:['Supprimer ton compte','Ton adresse et ta collection seront effacées pour toujours, sur tous tes appareils. Tape ton mot de passe pour confirmer.','Supprimer définitivement']};
  (function dessiner(mo,mail=''){
    const [t,p,b]=T[mo],mdp=mo!=='oubli';
    m.innerHTML=`<div class="sheet" role="dialog" aria-modal="true" aria-labelledby="cT"><div class="row"><h2 id="cT" class="grow">${t}</h2><button class="icon-btn" data-x aria-label="Fermer">✕</button></div><p>${p}</p>
      <form novalidate>${mo==='effacer'?'':`<label>Adresse e-mail<input id="cMail" type="email" name="email" autocomplete="${mo==='creer'?'email':'username'}" inputmode="email" autocapitalize="none" spellcheck="false" required></label>`}
      ${mdp?`<label>Mot de passe${mo==='creer'?' (8 caractères ou plus)':''}<span class="mdp"><input id="cMdp" type="password" name="password" autocomplete="${mo==='creer'?'new-password':'current-password'}" required><button type="button" id="cVoir">Afficher</button></span></label>`:''}
      <p class="err" role="alert"></p><button class="btn ${mo==='effacer'?'danger':'primary'} block" id="cOk">${b}</button></form>
      ${mo==='creer'?`<p class="small muted">Ton adresse sert seulement à te connecter et à récupérer ton mot de passe. <button class="lnk" data-doc="privacy">Politique de confidentialité</button></p><button class="btn ghost block" data-m="entrer">J’ai déjà un compte</button>`:mo==='entrer'?`<button class="lnk" data-m="oubli">Mot de passe oublié ?</button><button class="btn ghost block" data-m="creer">Créer un compte</button>`:mo==='oubli'?`<button class="btn ghost block" data-m="entrer">Retour</button>`:''}</div>`;
    const q=s=>m.querySelector(s),ml=q('#cMail'),md=q('#cMdp'),er=q('.err'),ok=q('#cOk');if(ml)ml.value=mail;
    q('[data-x]').onclick=fin;m.querySelectorAll('[data-m]').forEach(x=>x.onclick=()=>dessiner(x.dataset.m,ml?ml.value:''));
    if(md)q('#cVoir').onclick=()=>{const v=md.type==='password';md.type=v?'text':'password';q('#cVoir').textContent=v?'Masquer':'Afficher';md.focus()};
    (ml&&!ml.value?ml:md||ml).focus();
    q('form').onsubmit=async e=>{e.preventDefault();er.textContent='';
      const email=ml?ml.value.trim():X.email,password=md?md.value:'';
      if(ml&&!/^\S+@\S+\.\S+$/.test(email)){er.textContent=MOTS.INVALID_EMAIL;return ml.focus()}
      if(mo==='creer'&&password.length<8){er.textContent=MOTS.WEAK_PASSWORD;return md.focus()}
      if(md&&!password){er.textContent='Tape ton mot de passe.';return md.focus()}
      ok.disabled=true;ok.textContent='Un instant…';
      try{
        if(mo==='oubli'){await auth('sendOobCode',{requestType:'PASSWORD_RESET',email}).catch(x=>{if(!/EMAIL_NOT_FOUND/.test(x.code))throw x});dessiner('entrer',email);m.querySelector('.sheet p').textContent='Si un compte existe avec cette adresse, un e-mail vient de partir. Regarde aussi dans les indésirables.';return}
        if(mo==='effacer'){const j=await auth('signInWithPassword',{email,password,returnSecureToken:true});const vu=X;ouvrir(j);Object.assign(X,{vu:vu.vu,maj:vu.maj});clearTimeout(minuteur);await doc('DELETE').catch(x=>{if(x.statut!==404)throw x});await auth('delete',{idToken:X.jeton});if(window.MARCHE&&MARCHE.oublier)await MARCHE.oublier();vider('Ton compte est supprimé');return}
        const j=await auth(mo==='creer'?'signUp':'signInWithPassword',{email,password,returnSecureToken:true});
        ouvrir(Object.assign({email},j));etat='attente';
        if(mo==='creer')auth('sendOobCode',{requestType:'VERIFY_EMAIL',idToken:X.jeton}).catch(()=>{});
        await synchro({tirer:true}).catch(()=>{});
        fin();if(etat==='ok')toast(mo==='creer'?'Compte créé':'Tu es connecté','Ta collection te suit sur tous tes appareils');render()
      }catch(x){er.textContent=mot(x);ok.disabled=false;ok.textContent=b}}
  })(mode)}

/* Déconnexion et suppression : cet appareil redevient un invité, sans la collection du compte */
function vider(titre){X=null;garder();save=()=>{};
  try{localStorage.setItem(LS_KEY,JSON.stringify(Object.assign(defState(),{consent:S.consent,theme:S.theme,v2:true,v4:true,v7:true,v14:true,v27:true,intro:true})));sessionStorage.setItem('cc-mot',titre)}catch(e){}
  location.reload()}
async function sortir(b){
  b.disabled=true;
  try{clearTimeout(minuteur);await synchro({dire:true});if((S.updatedAt||0)>(X.maj||0))await synchro({tirer:true,dire:true});vider('Tu es déconnecté')}
  catch(e){b.disabled=false;
    if(b.dataset.sur)return vider('Tu es déconnecté');
    b.dataset.sur=1;b.textContent='Me déconnecter quand même';toast('Synchronisation impossible','Tes derniers gains ne sont pas encore dans ton compte')}}

const heureDe=t=>new Date(t).toLocaleTimeString('fr-BE',{hour:'2-digit',minute:'2-digit'});
const phrase=()=>etat==='ok'?'Collection synchronisée à '+heureDe(quandOk)+'.':etat==='horsligne'?'Hors ligne : la synchronisation reprendra toute seule.':etat==='reconnexion'?'Ta session a expiré. Reconnecte-toi pour synchroniser.':etat==='erreur'?'La synchronisation a échoué. Tes cartes restent sur cet appareil.':'Synchronisation en cours…';
function panneau(){
  return X?`<section class="panel" id="cpt"><h3>Mon compte</h3><p id="cMailVu"></p><p class="small muted" id="cEtat" role="status"></p><div class="row" style="flex-wrap:wrap">${etat==='reconnexion'?'<button class="btn sm primary" id="cRe">Me reconnecter</button>':'<button class="btn sm" id="cSync">Synchroniser</button>'}<button class="btn sm" id="cSortir">Me déconnecter</button><button class="btn sm ghost danger" id="cSuppr">Supprimer mon compte</button></div></section>`
   :`<section class="panel" id="cpt"><h3>Tu joues en invité</h3><p class="small">Ta collection reste sur cet appareil. Avec un compte gratuit, tu la retrouves sur ton téléphone et ton ordinateur.</p><div class="row" style="flex-wrap:wrap"><button class="btn sm primary" id="cCreer">Créer un compte</button><button class="btn sm" id="cEntrer">Me connecter</button></div></section>`}
function peindre(){const e=document.querySelector('#cEtat');if(e)e.textContent=phrase();const m=document.querySelector('#cMailVu');if(m&&X)m.textContent=X.email}
function brancher(){const on=(i,f)=>{const b=document.getElementById(i);if(b)b.onclick=()=>f(b)};
  on('cCreer',()=>fenetre('creer'));on('cEntrer',()=>fenetre('entrer'));on('cRe',()=>fenetre('entrer'));on('cSortir',sortir);on('cSuppr',()=>fenetre('effacer'));
  on('cSync',async b=>{b.disabled=true;await synchro({tirer:true});b.disabled=false});on('cPlus',()=>{S.sansCompte=true;save();render()});peindre()}
const _profil=renderProfile;renderProfile=function(){_profil();const v=document.querySelector('#view .view');if(!v)return;
  (v.firstElementChild||v).insertAdjacentHTML(v.firstElementChild?'afterend':'beforeend',panneau());
  if(X){const d=v.querySelector('#myData p');if(d)d.firstChild.textContent='Ta progression est dans ce navigateur et dans ton compte. ';const f=v.querySelector('#delData');if(f)f.remove()}
  brancher()};
/* Invitation discrète sur l'accueil, après la première partie et une seule fois */
const _accueil=renderHome;renderHome=function(){_accueil();const v=document.querySelector('#view .view');if(!v||X||S.sansCompte||!(S.stats.played>0))return;
  const pied=v.querySelector('.legal-foot'),h=`<section class="panel" id="cInvite"><h3>Garde ta collection partout</h3><p class="small">Crée un compte gratuit pour la retrouver sur tous tes appareils.</p><div class="row"><button class="btn sm primary" id="cCreer">Créer un compte</button><button class="btn sm" id="cPlus">Rester invité</button></div></section>`;
  pied?pied.insertAdjacentHTML('beforebegin',h):v.insertAdjacentHTML('beforeend',h);brancher()};
/* Porte d'entrée : jouer en invité reste le premier choix */
function porte(){const m=document.querySelector('.modal.gate'),ok=m&&m.querySelector('#gOk');if(!ok||m.querySelector('#gCompte'))return;
  for(const p of m.querySelectorAll('p.small'))p.innerHTML=p.innerHTML.replace('Ni compte, ni publicité, ni cookie.','Tu joues en invité, sans inscription. Ni publicité, ni cookie.');
  ok.insertAdjacentHTML('afterend','<button class="btn block" id="gCompte">J’ai 18 ans ou plus et un compte</button>');
  m.querySelector('#gCompte').onclick=()=>{fenetre('entrer');ok.click()}}
setTimeout(porte,420);

/* ---------- Pages légales ---------- */
const change=(k,l)=>{const f=DOCS[k][1];DOCS[k][1]=()=>l.reduce((t,[a,b])=>{if(!t.includes(a))console.warn('Texte légal introuvable :',a.slice(0,50));return t.replace(a,b)},f())};
change('privacy',[['stockée uniquement dans votre navigateur','stockée dans votre navigateur'],
 ['<tr><td>Adresse IP','<tr><td>Si vous créez un compte : adresse e-mail, mot de passe (haché par Google, illisible pour l\'éditeur), identifiant, dates de création et de connexion, copie de votre progression</td><td>Vous connecter et retrouver votre collection sur vos appareils (exécution du contrat, art. 6.1.b du RGPD)</td><td>Jusqu\'à la suppression du compte, possible à tout moment dans Profil, « Mon compte »</td></tr><tr><td>Si vous vendez ou enchérissez sur le marché : identifiant technique aléatoire, carte, prix et dates de l\'enchère, visibles des autres joueurs sans votre nom ni votre adresse</td><td>Faire fonctionner les enchères entre joueurs (exécution du contrat, art. 6.1.b du RGPD)</td><td>Jusqu\'au règlement de l\'enchère par le vendeur et l\'acheteur</td></tr><tr><td>Adresse IP'],
 ['L\'éditeur ne reçoit pas votre progression. Le jeu ne demande pas de compte, ne contient pas de publicité et ne mesure pas l\'audience.','Le compte est facultatif. Si vous jouez en invité, l\'éditeur ne reçoit pas votre progression, sauf les enchères que vous publiez sur le marché. Le jeu ne contient pas de publicité et ne mesure pas l\'audience.'],
 ['<h3>Transferts</h3><p>','<h3>Sous-traitant</h3><p>Les comptes et les copies de progression sont gérés par Google Firebase (Google Ireland Limited et Google LLC). Les progressions sont enregistrées dans l\'Union européenne ; les données de connexion peuvent être traitées aux États-Unis. <a href="https://firebase.google.com/support/privacy" target="_blank" rel="noopener">Confidentialité de Firebase</a></p><h3>Transferts</h3><p>']]);
change('cookies',[['Cet enregistrement est nécessaire','Si vous avez un compte, votre session est gardée sous le nom « cc-compte ». Cet enregistrement est nécessaire']]);
change('cgu',[['Aucun compte n\'est nécessaire.','Le compte est facultatif et gratuit : il copie votre progression en ligne. Gardez votre mot de passe pour vous. Un compte utilisé pour perturber le service peut être supprimé.'],['sans avoir téléchargé de sauvegarde','sans compte et sans avoir téléchargé de sauvegarde']]);

/* ---------- Départ ---------- */
try{const t=sessionStorage.getItem('cc-mot');if(t){sessionStorage.removeItem('cc-mot');setTimeout(()=>toast(t,X?X.email:'Tu joues en invité'),900)}}catch(e){}
if(X)synchro({tirer:true,demarrage:true});
render();
window.COMPTES={base:{appel,auth,renouveler,RACINE,DOCU},synchro,fenetre,fusion,etat:()=>({etat,X})};
})();
