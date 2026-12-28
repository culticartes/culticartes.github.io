
/* ===== v30 : rejoindre plus vite, revenir plus souvent ===== */
{
document.head.insertAdjacentHTML('beforeend',`<style>
.ami30{background:var(--accent-soft);border-radius:12px;padding:12px 14px;font-size:16px;line-height:1.45;text-align:left}
.arch30{display:grid;grid-template-columns:repeat(auto-fill,minmax(82px,1fr));gap:8px}
.arch30 button{border:1.5px solid var(--line);border-radius:10px;background:var(--surface);color:var(--ink);min-height:52px;font:inherit;font-size:13px;line-height:1.25;cursor:pointer;padding:6px}
.arch30 button b{display:block;font-family:var(--f-display);font-size:18px}
.arch30 button[disabled]{opacity:.55;cursor:default}
.rap30{display:flex;gap:8px;flex-wrap:wrap;align-items:center}
.rap30 select{font:inherit;font-size:16px;min-height:44px;border:1.5px solid var(--line);border-radius:10px;background:var(--surface);color:var(--ink);padding:0 10px}
</style>`);

/* --- Cartes mieux choisies : les cartes écrites à la main, avec photo, passent devant tant qu'il en reste --- */
const _gw30=guessW;guessW=d=>/^Wd/.test(d.id)?_gw30(d):_gw30(d)*6;
const _dc30=drawCards;drawCards=function(type){
  const out=_dc30(type);if(type==='col')return out;
  const main=visible().filter(d=>!d.enc&&!owned(d));
  for(const o of out){
    if(!o.d.enc||owned(o.d)||Math.random()>.65)continue;
    const p=main.filter(d=>d.rar===o.d.rar&&!out.some(x=>x.d===d));if(p.length)o.d=p[Math.floor(Math.random()*p.length)];
  }
  return out;
};

/* Une carte retirée de l'album ne sort plus au défi du jour (à partir du nº 59, pour ne pas changer celui d'aujourd'hui) */
const ecartees30=new Set(window.QC26?QC26.out.map(x=>x.id):[]);
const _di30=dailyIds;dailyIds=day=>{
  const ids=_di30(day);if(day<59||!ids.some(i=>RETIRED.has(i)))return ids;
  const r=rng(day*17+5);return ids.map(id=>{if(!RETIRED.has(id))return id;const p=SAFE.filter(x=>x.rar===BYID[id].rar&&!RETIRED.has(x.id)&&!ecartees30.has(x.id)&&!ids.includes(x.id));return p[Math.floor(r()*p.length)].id});
};

/* Une carte trouvée dans un défi passé est gagnée entière, comme au défi du jour */
const _gc30=gainCard;gainCard=(d,holo,res,mode)=>_gc30(d,holo,res,SES&&SES.opts&&SES.opts.arch?'daily':mode===undefined?SES&&SES.mode:mode);

/* --- Un seul message à la fois, et jamais par-dessus une question --- */
const _to30=toast;let FILE30=[],TT30=null;
const vider30=()=>{
  TT30=null;if(!FILE30.length)return;
  if(roundActive()||document.querySelector('.modal.gate')){TT30=setTimeout(vider30,400);return}
  const l=FILE30;FILE30=[];$('#toasts').innerHTML='';
  if(l.length===1)_to30(...l[0]);else _to30(l.length+(l.every(x=>/^(\+|Badge|Mission|Niveau)/.test(x[0]))?' récompenses':' messages'),l.map(x=>x[0]).join(' · '));
};
toast=(t,s)=>{FILE30.push([t,s]);if(!TT30)TT30=setTimeout(vider30,250)};

/* --- Le score du défi du jour voyage dans le lien : #j<jour>-<points>-<indices> --- */
let AMI30=null,ASEEN30='';
const lireAmi30=()=>{const h=location.hash.match(/^#j(\d{1,5})-(\d{1,2})-([0-5]{3})$/);if(!h||location.hash===ASEEN30)return false;ASEEN30=location.hash;
  const pts=[...h[3]].reduce((a,c)=>a+(+c?6-c:0),0);if(pts!==+h[2])return false;AMI30={day:+h[1],pts,pat:h[3]};return true};
lireAmi30();window.addEventListener('hashchange',()=>{if(lireAmi30()&&stage.hidden){setTab('home')}});
const _ds30=dailyShareText;dailyShareText=function(day){
  const t=_ds30(day),st=S.daily[day];if(!t||!ARTIFACT_URL||st.res.length<3)return t;
  const pts=st.res.reduce((a,r)=>a+r.pts,0);
  return t.replace(/\n[^\n]*$/,'')+'\n'+ARTIFACT_URL+'/#j'+day+'-'+pts+'-'+st.res.map(r=>r.ok?r.rev:0).join('');
};
const amiDuJour30=()=>AMI30&&AMI30.day===today()?AMI30:null;
const duel30=pts=>{const a=amiDuJour30();if(!a)return '';
  return `<div class="ami30">${pts>a.pts?`<b>Tu bats ton ami : ${pts} à ${a.pts}.</b> Renvoie-lui ton score.`:pts===a.pts?`<b>Égalité avec ton ami : ${pts} partout.</b> La revanche est demain.`:`<b>Ton ami garde l'avantage : ${a.pts} à ${pts}.</b> La revanche est demain.`}</div>`};

/* --- Partager avec le menu du téléphone, copier ailleurs --- */
const _ct30=copyText;copyText=function(text,btn,slot){
  if(navigator.share&&matchMedia('(pointer:coarse)').matches){navigator.share({text}).catch(e=>{if(!e||e.name!=='AbortError')_ct30(text,btn,slot)});return}
  _ct30(text,btn,slot);
};

/* --- Rappel quotidien dans l'agenda du joueur, sans compte ni notification --- */
const ics30=h=>{
  const d=new Date();d.setDate(d.getDate()+1);const p=n=>String(n).padStart(2,'0'),j=''+d.getFullYear()+p(d.getMonth()+1)+p(d.getDate());
  return ['BEGIN:VCALENDAR','VERSION:2.0','PRODID:-//CultiCartes//FR','BEGIN:VEVENT','UID:rappel-'+Date.now()+'@culticartes','DTSTAMP:'+new Date().toISOString().replace(/[-:]|\.\d+/g,''),'DTSTART:'+j+'T'+p(h)+'0000','DURATION:PT5M','RRULE:FREQ=DAILY','SUMMARY:Défi CultiCartes','DESCRIPTION:Trois sujets à deviner : '+ARTIFACT_URL,'URL:'+ARTIFACT_URL,'TRANSP:TRANSPARENT','BEGIN:VALARM','ACTION:DISPLAY','DESCRIPTION:Défi CultiCartes','TRIGGER:PT0M','END:VALARM','END:VEVENT','END:VCALENDAR',''].join('\r\n');
};
let INST30=null;
window.addEventListener('beforeinstallprompt',e=>{e.preventDefault();INST30=e;if(stage.hidden&&TAB==='home')render()});
window.addEventListener('appinstalled',()=>{INST30=null});
const app30=()=>matchMedia('(display-mode:standalone)').matches||navigator.standalone;
const ios30=/iPhone|iPad/.test(navigator.userAgent);
const rappel30=()=>S.rappel?'':`<section class="panel" id="rap30"><h3 style="font-size:20px">Reviens demain pour garder ta série</h3>
  <p class="small muted">Le prochain défi arrive dans ${untilMidnight()}. Ajoute un rappel à ton agenda : il reste sur ton appareil, et tu peux le supprimer quand tu veux.</p>
  <div class="rap30"><select id="rapH" aria-label="Heure du rappel">${[8,12,18,21].map(h=>`<option value="${h}" ${h===18?'selected':''}>${h} h</option>`).join('')}</select><button class="btn" id="rapOk">Ajouter le rappel</button>${INST30&&!app30()?'<button class="btn" id="instOk">Installer le jeu</button>':''}<button class="lnk" id="rapNon">Non merci</button></div>
  ${ios30&&!app30()?'<p class="small muted">Sur iPhone, tu peux aussi garder le jeu sous la main : touche Partager, puis « Sur l\'écran d\'accueil ».</p>':''}</section>`;
const lierRappel30=()=>{
  const fin=()=>{S.rappel=1;save();const r=$('#rap30');if(r)r.remove()};
  const o=$('#rapOk');if(o)o.onclick=()=>{enregistrer('rappel-culticartes.ics',new Blob([ics30(+$('#rapH').value)],{type:'text/calendar'}));fin();toast('Rappel prêt','Ouvre le fichier pour l\'ajouter à ton agenda')};
  const n=$('#rapNon');if(n)n.onclick=fin;
  const i=$('#instOk');if(i)i.onclick=()=>{const e=INST30;INST30=null;i.remove();if(e)e.prompt()};
};

/* --- Défis des jours passés --- */
const dateDe30=day=>new Date(EPOCH+(day-1)*864e5).toLocaleDateString('fr-FR',{day:'numeric',month:'short',timeZone:'UTC'});
const faitLe30=day=>{const st=S.daily[day];if(st&&st.res.length>=3)return st.res.reduce((a,r)=>a+r.pts,0);return S.arch&&S.arch[day]!==undefined?S.arch[day]:null};
const jouerArch30=day=>startSession('duel',dailyIds(day),{arch:day,vs:null});
let ARCHN30=6;
const passes30=()=>{const l=[];for(let d=today()-1;d>=1;d--)l.push(d);return l};
const archPanel30=()=>{
  const l=passes30(),reste=l.filter(d=>faitLe30(d)===null).length;
  return `<section class="panel" id="arch30"><div class="row"><h3 class="grow">Défis des jours passés</h3><span class="chip">${reste?reste+' à jouer':'tous joués'}</span></div>
    <p class="small muted">Trois sujets par défi. Ils remplissent ton album, sans compter dans ta série.</p>
    <div class="arch30">${l.slice(0,ARCHN30).map(d=>{const f=faitLe30(d);return `<button data-arch="${d}" ${f===null?'':'disabled'}><b>${dateDe30(d)}</b>${f===null?'Jouer':f+'/15'}</button>`}).join('')}</div>
    ${l.length>ARCHN30?'<button class="btn ghost" id="archPlus">Voir les autres</button>':''}</section>`;
};
const lierArch30=()=>{
  document.querySelectorAll('[data-arch]').forEach(b=>b.onclick=()=>jouerArch30(+b.dataset.arch));
  const p=$('#archPlus');if(p)p.onclick=()=>{ARCHN30+=24;const y=scrollY;renderHome();scrollTo(0,y)};
};
const _st30=sesTitle;sesTitle=()=>SES&&SES.opts&&SES.opts.arch?'Défi du '+dateDe30(SES.opts.arch):_st30();

/* --- Une question du défi du jour quittée se reprend, avec un indice de plus --- */
const _cs30=closeStage;closeStage=function(){if(roundActive()&&SES.mode==='daily')SES.round.over=true;_cs30()};

/* --- Fin de partie --- */
const _es30=endSession;endSession=function(){
  const o=(SES&&SES.opts)||{},res=SES?SES.results.slice():[],pts=res.reduce((a,r)=>a+r.pts,0),mode=SES&&SES.mode;
  if(o.arch){
    S.arch=S.arch||{};S.arch[o.arch]=pts;save();SES.mode='arch';_es30();
    const t=stageIn.querySelector('.stage-head .t');if(t)t.textContent='Défi du '+dateDe30(o.arch);
    const n=passes30().find(d=>faitLe30(d)===null);
    if(n){const d=$('#done');d.classList.remove('primary');d.insertAdjacentHTML('afterend',`<button class="btn primary" id="suiv30">Défi du ${dateDe30(n)}</button>`);$('#suiv30').onclick=()=>jouerArch30(n)}
    return;
  }
  _es30();
  if(mode==='daily'){
    const sh=$('#share');
    if(sh){sh.textContent='Défier un ami avec mon score';sh.closest('.panel').insertAdjacentHTML('afterbegin',duel30(pts))}
    const sum=stageIn.querySelector('.sum-list'),n=passes30().find(d=>faitLe30(d)===null);
    if(sum)sum.insertAdjacentHTML('afterend',rappel30());lierRappel30();
    const d=$('#done');if(d&&n){d.classList.remove('primary');d.insertAdjacentHTML('afterend','<button class="btn primary" id="suiv30">Jouer le défi d\'un autre jour</button>');$('#suiv30').onclick=()=>jouerArch30(n)}
    preparer30();
  }
};

/* --- Accueil --- */
const _rh30=renderHome;renderHome=function(){
  _rh30();const lead=document.querySelector('#view .panel.lead');if(!lead)return;
  const st=S.daily[today()],done=st&&st.res.length>=3,a=amiDuJour30();
  if(a)lead.querySelector('.daily-head').insertAdjacentHTML('afterend',done?duel30(st.res.reduce((x,r)=>x+r.pts,0)):`<div class="ami30"><b>Ton ami a fait ${a.pts}/15.</b> Ce sont les mêmes trois sujets pour toi : fais mieux.</div>`);
  const sd=$('#shareDaily');if(sd)sd.textContent='Défier un ami avec mon score';
  lead.insertAdjacentHTML('afterend',(done?rappel30():'')+archPanel30());lierArch30();lierRappel30();
  if(window.LEGER){const m=$('#playFree');if(m)m.closest('.panel').insertAdjacentHTML('beforeend','<p class="small muted">Tu joues avec les cartes de départ. L\'encyclopédie de plus de 36 000 cartes s\'ajoute toute seule à ta prochaine visite. <button class="lnk" id="tout30">L\'ajouter maintenant</button></p>');
    const t=$('#tout30');if(t)t.onclick=()=>{S.complet=1;save();location.reload()}}
};

/* --- Le reste des cartes se télécharge pendant que le nouveau joueur lit son score --- */
let PREP30=false;
const preparer30=()=>{if(PREP30||!window.LEGER)return;PREP30=true;(window.SUITE||[]).forEach(u=>fetch(u,{priority:'low'}).then(r=>r.blob()).catch(()=>{}))};
if('serviceWorker' in navigator&&location.protocol==='https:')window.addEventListener('load',()=>navigator.serviceWorker.register('/sw.js').catch(()=>{}));
}
