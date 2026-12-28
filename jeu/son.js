
/* ===== v31 : sons fabriqués par le navigateur, aucun fichier à télécharger ===== */
const SON=(()=>{
  let cx=null,sortie=null;
  const actif=()=>S.son!==false;
  const ouvrir=()=>{try{if(!cx){const A=window.AudioContext||window.webkitAudioContext;if(!A)return;cx=new A();brancher(cx)}if(cx.state!=='running')cx.resume().catch(()=>{})}catch(e){}};
  const brancher=c=>{sortie=c.createGain();sortie.gain.value=.5;const k=c.createDynamicsCompressor();sortie.connect(k);k.connect(c.destination)};
  for(const e of ['pointerdown','keydown','touchend'])document.addEventListener(e,()=>{if(actif())ouvrir()},{capture:true,passive:true});
  const note=(f,t=0,d=.3,g=.3,type='triangle')=>{
    const o=cx.createOscillator(),v=cx.createGain(),t0=cx.currentTime+t;o.type=type;o.frequency.value=f;
    v.gain.setValueAtTime(.0001,t0);v.gain.exponentialRampToValueAtTime(g,t0+.012);v.gain.exponentialRampToValueAtTime(.0001,t0+d);
    o.connect(v);v.connect(sortie);o.start(t0);o.stop(t0+d+.05);return o;
  };
  const souffle=(t,d,g,f0,f1,q=1)=>{
    const n=Math.floor(cx.sampleRate*d),b=cx.createBuffer(1,n,cx.sampleRate),a=b.getChannelData(0);
    for(let i=0;i<n;i++)a[i]=(Math.random()*2-1)*(.55+.45*Math.sign(Math.sin(i/90+Math.sin(i/700)*4)));
    const s=cx.createBufferSource(),fl=cx.createBiquadFilter(),v=cx.createGain(),t0=cx.currentTime+t;s.buffer=b;fl.type='bandpass';fl.Q.value=q;
    fl.frequency.setValueAtTime(f0,t0);fl.frequency.exponentialRampToValueAtTime(f1,t0+d);
    v.gain.setValueAtTime(.0001,t0);v.gain.exponentialRampToValueAtTime(g,t0+d*.15);v.gain.exponentialRampToValueAtTime(.0001,t0+d);
    s.connect(fl);fl.connect(v);v.connect(sortie);s.start(t0);
  };
  const G=[523.25,587.33,659.25,783.99,880,1046.5,1174.66,1318.5,1567.98,2093];
  const J={
    trouve(rev){const n=[0,2,3,5,7,8].slice(0,Math.max(2,7-rev));n.forEach((k,i)=>note(G[k],i*.075,.42,.26));if(rev===1)[7,8,9].forEach((k,i)=>note(G[k],.5+i*.06,.6,.1,'sine'))},
    rate(){note(311,0,.28,.2);note(233,.16,.5,.2)},
    non(){note(196,0,.18,.45,'square').frequency.exponentialRampToValueAtTime(130,cx.currentTime+.16)},
    indice(){note(659,0,.1,.26,'sine');note(988,.07,.16,.24,'sine')},
    secoue(){for(let i=0;i<4;i++)souffle(i*.14,.1,.6,1800,2600,1.4)},
    dechire(){souffle(0,.5,.55,900,5200,.8);note(110,.36,.4,.3,'sine')},
    carte(r,brille){
      souffle(0,.12,.14,2600,900,1.2);const t=.16;
      if(r==='c')note(G[0],t,.25,.16);
      else if(r==='r')[0,3].forEach((k,i)=>note(G[k],t+i*.08,.35,.2));
      else if(r==='e')[0,2,3,5].forEach((k,i)=>note(G[k],t+i*.07,.5,.22));
      else{const m=r==='m';[0,2,3,5,7,8].forEach((k,i)=>note(G[k],t+i*.07,.8,.22));[0,2,3,5].forEach(k=>note(G[k]/(m?2:1),t+.5,m?1.8:1.2,.16,m?'sawtooth':'triangle'));for(let i=0;i<(m?12:6);i++)note(G[5+i%5]*(i%2?1:1.5),t+.6+i*.07,.4,.05,'sine')}
      if(brille)[6,8,9].forEach((k,i)=>note(G[k],t+.25+i*.05,.7,.07,'sine'));
    },
    fin(bien){(bien?[0,3,5,7,5,9]:[0,2,3]).forEach((k,i)=>note(G[k],i*.12,.5,.22));if(bien)[0,2,3].forEach(k=>note(G[k],.75,1.1,.14))}
  };
  return {joue(n,...a){if(!actif())return;ouvrir();if(!cx||document.hidden)return;try{J[n](...a)}catch(e){}},
    essai(c,n,...a){cx=c;brancher(c);J[n](...a)}};
})();
{
const ICO=on=>`<svg aria-hidden="true" focusable="false" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M4 9v6h4l5 4V5L8 9z"/>${on?'<path d="M16.5 8.5a5 5 0 0 1 0 7M19 6a8.5 8.5 0 0 1 0 12"/>':'<path d="M17 9.5l5 5M22 9.5l-5 5"/>'}</svg>`;
const bouton=c=>`<button class="${c}" type="button" data-son aria-pressed="${S.son!==false}" aria-label="${S.son!==false?'Couper le son':'Activer le son'}">${ICO(S.son!==false)}</button>`;
document.head.insertAdjacentHTML('beforeend','<style>[data-son]{display:inline-grid;place-items:center;min-width:36px}@media(max-width:560px){header [data-son]{display:none}}</style>');
const th=$('#themeBtn');if(th)th.insertAdjacentHTML('beforebegin',bouton('chip'));
const _cp31=comfortPanel;comfortPanel=()=>_cp31().replace(/<\/section>$/,`<div class="row"><span class="grow">Sons du jeu</span>${bouton('chip')}</div></section>`);
const _sh31=stageHead;stageHead=(t,p)=>_sh31(t,p).replace(/<\/div>$/,bouton('icon-btn')+'</div>');
document.addEventListener('click',e=>{
  const b=e.target.closest('[data-son]');if(!b)return;S.son=S.son===false;save();
  document.querySelectorAll('[data-son]').forEach(x=>{x.innerHTML=ICO(S.son);x.setAttribute('aria-pressed',S.son);x.setAttribute('aria-label',S.son?'Couper le son':'Activer le son')});
  if(S.son)SON.joue('indice');
});
const _fr31=finishRound;finishRound=function(ok,reason,silent){const deja=!SES||!SES.round||SES.round.over,rev=deja?0:SES.round.rev;_fr31(ok,reason,silent);if(!deja&&!silent)SON.joue(ok?'trouve':'rate',rev)};
const _rr31=renderRound;renderRound=function(fresh){_rr31(fresh);const R=SES&&SES.round;if(fresh&&R&&R.rev>1)SON.joue(/^Ce n'est pas/.test(R.msg)?'non':'indice')};
const _dc31=drawChrono;drawChrono=function(good){_dc31(good);if(good)SON.joue('trouve',3)};
const _es31=endSession;endSession=function(){const r=SES?SES.results.slice():[];_es31();if(r.length>1)SON.joue('fin',r.every(x=>x.ok))};
}
