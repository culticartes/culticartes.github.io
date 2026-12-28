/* Marché entre joueurs. Les enchères sont des documents Firestore, et les règles (firestore.rules, branche atelier) décident qui peut écrire quoi.
   Regarder ne demande rien. À la première vente ou mise, le joueur reçoit une identité anonyme, rangée avec sa progression (S.mk).
   Sans base de données (config.js vide), le jeu dit clairement qu'on échange avec des robots. */
(()=>{
const _corps=renderMarketBody,avant=h=>{const v=document.querySelector('#mktBody>.view')||document.querySelector('#mktBody');if(v)v.insertAdjacentHTML('afterbegin',h)};
const F=window.COMPTES&&COMPTES.base;
if(!F){renderMarketBody=function(){_corps();avant('<p class="note small" id="mkNote">Pour l’instant, tu achètes et tu vends avec des robots. Les enchères entre joueurs arrivent bientôt : tes amis ne voient pas encore les tiennes.</p>')};return}

const COL=F.DOCU+'/marche/',LOTS=new Map(),JT={};
let vu=null,plein=0,charge=null,etat='',regle=0,encours=null;
const miens=()=>new Set(S.mk?Object.keys(S.mk.id):[]);
if(S.mk)ME=S.mk.cur;

/* ---------- Accès à la base ---------- */
const poster=(u,b,t)=>F.appel(F.RACINE+F.DOCU+u,{method:'POST',headers:{'Content-Type':'application/json',...(t?{Authorization:'Bearer '+t}:{})},body:JSON.stringify(b)});
const garderJeton=(uid,t,s)=>{JT[uid]={t,fin:Date.now()+(+s-120)*1000}};
async function moi(){
  if(!S.mk){const j=await F.auth('signUp',{returnSecureToken:true});S.mk={cur:j.localId,id:{[j.localId]:j.refreshToken}};garderJeton(j.localId,j.idToken,j.expiresIn);ME=j.localId;save()}
  return S.mk.cur}
async function jeton(uid){
  if(!JT[uid]||Date.now()>JT[uid].fin){const j=await F.renouveler(S.mk.id[uid]);garderJeton(uid,j.id_token,j.expires_in);if(j.refresh_token!==S.mk.id[uid]){S.mk.id[uid]=j.refresh_token;save()}}
  return JT[uid].t}
const V=v=>typeof v==='boolean'?{booleanValue:v}:typeof v==='number'?{integerValue:String(v)}:v instanceof Date?{timestampValue:v.toISOString()}:{stringValue:v};
const champs=o=>Object.fromEntries(Object.entries(o).map(([k,v])=>[k,V(v)]));
const lireV=v=>'integerValue' in v?+v.integerValue:'booleanValue' in v?v.booleanValue:'timestampValue' in v?Date.parse(v.timestampValue):v.stringValue;
const ouvrirDoc=d=>Object.assign(Object.fromEntries(Object.entries(d.fields||{}).map(([k,v])=>[k,lireV(v)])),{id:d.name.split('/').pop(),vt:d.updateTime});
const MAJ=[{fieldPath:'maj',setToServerValue:'REQUEST_TIME'}];
const ecrire=async(uid,w)=>poster(':commit',{writes:[w]},await jeton(uid));
/* La version lue doit être encore la bonne : deux joueurs ne peuvent pas gagner la même enchère */
const changer=(uid,id,o,vt)=>ecrire(uid,{update:{name:COL+id,fields:champs(o)},updateMask:{fieldPaths:Object.keys(o)},currentDocument:{updateTime:vt},updateTransforms:MAJ});
const effacer=(uid,id)=>ecrire(uid,{delete:COL+id});
/* Lit des enchères précises, avec l'heure du serveur : l'horloge du téléphone peut être fausse */
async function voir(ids){const r=await poster(':batchGet',{documents:ids.map(i=>COL+i)});return r.map(x=>x.found?{x:ouvrirDoc(x.found),lu:Date.parse(x.readTime)}:{id:x.missing.split('/').pop(),x:null,lu:Date.parse(x.readTime)})}
const refus=e=>e&&e.statut>=400&&e.statut<500&&e.statut!==429;

/* ---------- Enchères des autres ---------- */
const sain=x=>/^[A-Za-z0-9]{20}$/.test(x.id)&&typeof x.card==='string'&&[x.start,x.cap,x.inc,x.now,x.bid,x.expires].every(Number.isFinite);
async function chercher(){
  const tout=!vu||Date.now()-plein>6e5,f=tout?['expires',new Date()]:['maj',new Date(vu-4000)];
  const r=await poster(':runQuery',{structuredQuery:{from:[{collectionId:'marche'}],where:{fieldFilter:{field:{fieldPath:f[0]},op:'GREATER_THAN',value:V(f[1])}},orderBy:[{field:{fieldPath:f[0]}}],limit:150}});
  if(tout){LOTS.clear();plein=Date.now()}
  for(const l of r){if(l.readTime)vu=Date.parse(l.readTime);if(l.document){const x=ouvrirDoc(l.document);if(sain(x))LOTS.set(x.id,x)}}}
function rafraichir(){
  if(charge)return charge;
  charge=chercher().then(()=>{etat='ok'},()=>{etat='panne'}).finally(()=>{charge=null;if(TAB==='market'&&!(document.activeElement&&document.activeElement.matches('#mktBody input,#mktBody select')))renderMarketBody()});
  return charge}
docLot=function(x){const d=BYID[x.card],m=miens();
  return {key:'M'+x.id,id:x.id,d,holo:!!x.holo,ref:d?cote(d,!!x.holo):0,start:x.start,cap:x.cap,inc:x.inc,now:x.now,bot:BOT_NAMES[x.id.charCodeAt(0)%BOT_NAMES.length],starts:x.cree,ends:x.expires,player:true,seller:x.seller,vt:x.vt,P:x.bid?{bid:x.bid,bidder:m.has(x.bidder)?ME:x.bidder}:null}};
const ouvertes=()=>{const m=miens(),n=Date.now();return [...LOTS.values()].filter(x=>x.status==='open'&&x.expires>n&&!m.has(x.seller))};
playerLots=function(){const v=new Set(visible());return ouvertes().filter(x=>v.has(BYID[x.card])).map(docLot)};
myDoc=L=>{const x=L.dbId&&LOTS.get(L.dbId);return x&&x.bid?{bid:x.bid,bidder:x.bidder}:null};

/* ---------- Vendre ---------- */
const hasard=()=>{const A='ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789';return [...crypto.getRandomValues(new Uint8Array(20))].map(b=>A[b%62]).join('')};
const rendre=(L,titre)=>{L.status=titre==='Enchère sans acheteur'?'expired':'cancel';collect(BYID[L.card],L.holo);save();toast(titre,BYID[L.card].name+' revient dans ton album')};
listAuction=async function(d,holo,start,hours){
  if(S.myAuc.filter(l=>l.status==='open').length>=20){toast('20 enchères au maximum','Attends la fin de l’une d’elles');return}
  const ref=cote(d,holo),champ=document.querySelector('#sfNow'),direct=champ?Math.round((+champ.value||0)/10)*10:0;
  start=Math.min(900000,Math.max(10,Math.round(start/10)*10));
  if(!removeCopy(d.id,holo))return;
  const t=Date.now(),L={id:'A'+t.toString(36),dbId:hasard(),card:d.id,holo:!!holo,start,starts:t,ends:t+hours*36e5,cap:Math.max(10,Math.round(ref*(.8+Math.random()*.6)/10)*10),inc:Math.max(10,Math.round(ref*.04/10)*10),now:direct>start?Math.min(1e6,direct):0,status:'open'};
  L.bot=BOT_NAMES[L.dbId.charCodeAt(0)%BOT_NAMES.length];
  S.myAuc.unshift(L);S.myAuc=S.myAuc.filter((l,i)=>i<40||l.status==='open');MK.sell=null;save();render();
  try{
    const uid=await moi();L.par=uid;save();
    await ecrire(uid,{update:{name:COL+L.dbId,fields:champs({seller:uid,card:L.card,holo:L.holo,start:L.start,cap:L.cap,inc:L.inc,now:L.now,bid:0,bidder:'',status:'open',paye:false,pris:false,expires:new Date(L.ends)})},currentDocument:{exists:false},updateTransforms:[...MAJ,{fieldPath:'cree',setToServerValue:'REQUEST_TIME'}]});
    L.sur=true;save();toast('Enchère en ligne',d.name+' · visible par tous les joueurs');rafraichir()
  }catch(e){
    /* Refus net : la carte revient. Réseau coupé : on ne sait pas si l'enchère est passée, le prochain passage vérifie. */
    if(refus(e)||!L.par)rendre(L,'Mise en vente impossible');else toast('Connexion coupée','Ton enchère sera vérifiée dès le retour du réseau');
    render()}};
cancelAuction=async function(L){
  if(!L||L.status!=='open')return;
  if(!L.dbId){L.status='cancel';collect(BYID[L.card],L.holo);save();toast('Enchère retirée',BYID[L.card].name+' revient dans ton album');render();return}
  try{await effacer(L.par,L.dbId);LOTS.delete(L.dbId);if(L.status==='open')rendre(L,'Enchère retirée')}
  catch(e){toast('Impossible',refus(e)?'Un joueur a déjà enchéri':'Pas de connexion. Réessaie dans un instant')}
  render()};
const _form=aucForm;aucForm=function(d){const c=S.cards[d.id],r=cote(d,c.n-c.h<=0);
  return _form(d).replace('<p class="small muted" id="sfHint">',`<label><span>Prix d’achat immédiat (0 pour aucun)</span><input type="number" id="sfNow" step="10" min="0" value="${Math.round(r*1.3/10)*10}"></label><p class="small muted" id="sfHint">`)};

/* ---------- Enchérir et acheter ---------- */
/* L'argent est bloqué avant l'envoi. En cas de doute (réseau), regler() tranche d'après la base. */
async function miser(L,montant,achat){
  const cle=L.key,av=S.mbids[cle],deja=av?av.bid:0;
  if(S.coins+deja<montant){toast('Cultisous insuffisants','Il te manque '+coins(montant-S.coins-deja));return}
  if(encours)return;encours=cle;
  let uid;try{uid=await moi()}catch(e){encours=null;toast('Marché injoignable','Réessaie dans un instant');return}
  S.coins+=deja-montant;S.mbids[cle]={bid:montant,card:L.d.id,holo:L.holo,ends:L.ends,doc:L.id,par:uid};save();updateHeader();
  try{
    await changer(uid,L.id,achat?{status:'vendu',bid:montant,bidder:uid}:{bid:montant,bidder:uid},L.vt);
    encours=null;
    if(achat){await regler(true)}else toast('Tu mènes l’enchère !',coins(montant)+' bloqués jusqu’à la fin');
  }catch(e){
    encours=null;
    if(refus(e)){S.coins+=montant-deja;if(av)S.mbids[cle]=av;else delete S.mbids[cle];save();updateHeader();toast('Trop tard','Un autre joueur vient de passer. Le prix est mis à jour.')}
    else toast('Connexion coupée','Ta mise sera vérifiée dès le retour du réseau');
  }
  await rafraichir();render()}
const _mise=bidLot;bidLot=async function(L,montant){
  if(!L.player)return _mise(L,montant);
  montant=Math.round(montant/10)*10;const st=lotState(L,L.P);
  if(st.ended){toast('Enchère terminée');return}
  if(!(montant>=st.min)){toast('Mise trop basse','Il faut au moins '+coins(st.min));return}
  if(L.now&&montant>=L.now)return miser(L,L.now,true);
  if(L.cap>=L.start&&montant<L.cap){S.tried[L.key]=montant;save();toast(L.bot+' surenchérit','Son enchère automatique est plus haute. Monte encore !');renderMarketBody();return}
  return miser(L,montant)};
const _ligne=lotRow;lotRow=function(L){const h=_ligne(L);if(!L.player||!L.now||lotState(L,L.P).price>=L.now)return h;
  return h.replace(/<\/div><\/li>$/,`<button class="btn sm lot-now" data-now="${L.id}">Acheter · ${fmt(L.now)}</button></div></li>`)};
document.addEventListener('click',e=>{const b=e.target.closest('[data-now]');if(!b)return;
  if(!b.dataset.sur){b.dataset.sur=1;b.textContent='Confirmer';b.classList.add('primary');return}
  const x=LOTS.get(b.dataset.now);b.disabled=true;if(x&&x.status==='open'&&x.expires>Date.now())miser(docLot(x),x.now,true);else toast('Enchère terminée')});

/* ---------- Règlement : chacun lit le résultat dans la base, met à jour sa collection, puis signe. Le second efface l'enchère. ---------- */
const signer34=(uid,x,quoi)=>(x[quoi==='paye'?'pris':'paye']?effacer(uid,x.id):changer(uid,x.id,{[quoi]:true},x.vt)).catch(()=>{});
async function regler(force){
  const ventes=S.myAuc.filter(l=>l.status==='open'&&l.dbId&&l.par),mises=Object.entries(S.mbids).filter(([k,b])=>b.doc&&k!==encours);
  if(!ventes.length&&!mises.length)return;
  const n=Date.now(),du=ventes.some(l=>n>l.ends+3000)||mises.some(([,b])=>n>b.ends+3000);
  if(!force&&n-regle<(du?30000:150000))return;regle=n;
  const ids=[...new Set([...ventes.map(l=>l.dbId),...mises.map(([,b])=>b.doc)])],R=new Map();
  try{for(let i=0;i<ids.length;i+=50)for(const r of await voir(ids.slice(i,i+50)))R.set(r.x?r.x.id:r.id,r)}catch(e){return}
  const m=miens(),fini=r=>r.x.status==='vendu'||r.lu>=r.x.expires,gagne=x=>x.bid>0&&(x.status==='vendu'||x.bid>=Math.max(x.cap,x.start));
  let ch=false;const suite=[];
  for(const L of ventes){const r=R.get(L.dbId);if(!r||L.status!=='open')continue;
    if(!r.x){if(L.sur)L.status='cancel';else rendre(L,'Mise en vente impossible');ch=true;continue}
    if(!L.sur){L.sur=true;ch=true}
    LOTS.set(r.x.id,r.x);if(!fini(r))continue;ch=true;const d=BYID[L.card];
    if(gagne(r.x)){L.status='sold';L.price=r.x.bid;L.buyer='un joueur';creditSale(r.x.bid,d.name,'joueur')}
    else{const st=lotState(docLot(r.x),null,r.x.expires);
      if(st.botLead){L.status='sold';L.price=st.price;L.buyer=st.lead;creditSale(st.price,d.name,'bot:'+st.lead)}else rendre(L,'Enchère sans acheteur')}
    suite.push(()=>r.x.bid?signer34(L.par,r.x,'paye'):effacer(L.par,r.x.id).catch(()=>{}))}
  for(const [k,b] of mises){const r=R.get(b.doc);if(!r||S.mbids[k]!==b)continue;const x=r.x,rembourser=t=>{delete S.mbids[k];S.coins+=b.bid;ch=true;toast(t,'Tes '+coins(b.bid)+' te sont rendus')};
    if(!x){rembourser('Enchère annulée');continue}
    LOTS.set(x.id,x);
    if(!m.has(x.bidder)){rembourser(x.status==='vendu'?'Carte déjà vendue':'Enchère dépassée');continue}
    if(x.bid!==b.bid){S.coins+=b.bid-x.bid;b.bid=x.bid;ch=true}
    if(!fini(r))continue;
    if(!gagne(x)){rembourser('Enchère perdue');continue}
    const d=BYID[x.card];if(!d)continue;
    delete S.mbids[k];const c=collect(d,!!x.holo);S.auctionsWon=(S.auctionsWon||0)+1;addTx('Enchère gagnée : '+d.name,-b.bid);ch=true;
    toast('Carte achetée : '+d.name,c.isNew?'Nouvelle carte dans ton album':'Ajoutée à ta collection');checkBadges();
    suite.push(()=>signer34(b.par,x,'pris'))}
  if(ch){save();updateHeader();if(TAB==='market'&&stage.hidden)renderMarketBody()}
  /* On signe après avoir enregistré : une coupure ici ne fait rien perdre */
  for(const f of suite)await f()}

/* ---------- Affichage ---------- */
renderMarketBody=function(){_corps();
  if(MK.tab==='sell')return;
  const cachees=window.LEGER?ouvertes().filter(x=>!BYID[x.card]).length:0;
  if(etat==='panne')avant('<p class="note small" id="mkNote">Les enchères des joueurs ne répondent pas pour l’instant. Celles des robots restent ouvertes.</p>');
  if(cachees){avant(`<p class="note small" id="mkPlus">${plural(cachees,'enchère')} de joueurs en plus avec toutes les cartes du jeu. <button class="lnk" id="mkTout">Les afficher</button></p>`);document.querySelector('#mkTout').onclick=()=>{S.complet=1;save();location.reload()}}
  for(const p of document.querySelectorAll('#mktBody p.small.muted'))if(p.textContent.startsWith('Les autres enchérisseurs sont des robots'))p.textContent=p.textContent.replace('Les autres enchérisseurs sont des robots, chacun avec un plafond secret','Des joueurs et des robots enchérissent. Chaque robot a un plafond secret')};
const _marche=renderMarket;renderMarket=function(){_marche();if(Date.now()-(renderMarket.t||0)>8000){renderMarket.t=Date.now();rafraichir()}};
setInterval(()=>{if(document.hidden)return;if(TAB==='market'&&stage.hidden)rafraichir();regler()},30000);
document.addEventListener('visibilitychange',()=>{if(!document.hidden)regler()});
setTimeout(()=>regler(true),3500);
window.MARCHE={rafraichir,regler,LOTS,oublier:async()=>{if(S.mk)for(const u of Object.keys(S.mk.id))await jeton(u).then(t=>F.auth('delete',{idToken:t})).catch(()=>{})}};
})();
