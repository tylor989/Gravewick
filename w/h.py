# ================= RELICS: every third round, choose one of three. Each changes how you play that run =================
r("const here=id=>","""// relics: found between rounds, kept for the run. d is the drawing on a 24 by 24 grid
const RELICS={
  echo:{name:'Echo Stone',col:'#7fe6ff',say:'Blinking leaves an echo behind. It explodes a moment later',d:'M7 20v-8a5 5 0 0 1 10 0v8l-2.5-2-2.5 2-2.5-2zM3 9a9 9 0 0 1 4-6M21 9a9 9 0 0 0-4-6'},
  coin:{name:'Hangman\\'s Coin',col:'#ffb638',say:'A headshot kill gives back 25 mana',d:'M12 3a9 9 0 1 0 .01 0zM12 7v4M9 11h6v3l-1.500 3h-3L9 14z'},
  salt:{name:'Grave Salt',col:'#f0e4cf',say:'Your staff strike sweeps everyone in front of you and throws them back',d:'M4 20L15 9M13 5l6 6M3 9a12 12 0 0 1 6-6M15 21a12 12 0 0 0 6-6'},
  glass:{name:'Cracked Hourglass',col:'#8fb4ff',say:'When you are nearly dead, every enemy slows to a crawl for 5 seconds. Needs 30 seconds to turn over',d:'M6 3h12M6 21h12M7 3c0 6 5 6 5 9s-5 3-5 9M17 3c0 6-5 6-5 9s5 3 5 9'},
  miser:{name:'Miser\\'s Ring',col:'#ffd34d',say:'Every 1,000 essence you hold unspent makes your spells hit 6% harder, up to 60%',d:'M12 9a6 6 0 1 0 .01 0zM8.500 4h7L18 6.500 12 9 6 6.500z'},
  split:{name:'Splitting Rune',col:'#ff9a4a',say:'Each rune bomb bursts into three more',d:'M12 3v7M12 10l-7 8M12 10l7 8M12 10v9M3 18h4M10 20h4M17 18h4'},
  mirror:{name:'Mirror Shard',col:'#d9d4ff',say:'Every fifth cast fires twice, and the second is free',d:'M8 3l8 3 3 8-6 7-8-5-1-8zM9 8l5 9M13 7l3 6'},
  lantern:{name:'Wandering Lantern',col:'#9dffcf',say:'A lantern floats at your side and throws souls at whatever comes close',d:'M8 8h8l1 9H7zM10 8V5h4v3M12 5V2M6 21h12M12 11v3'},
  blood:{name:'Borrowed Blood',col:'#ff5a5a',say:'Out of mana, your spells cast from your health instead. They can never kill you',d:'M12 3c5 7 6 9 6 12a6 6 0 0 1-12 0c0-3 1-5 6-12zM9 15a3 3 0 0 0 3 3'},
  nail:{name:'Coffin Nails',col:'#c9a27a',say:'Boards bite back. Tearing one off a window costs the dead a quarter of their life',d:'M8 3h8M12 3v14l-1.500 4M5 9h14M5 14h14'},
  heart:{name:'Still Heart',col:'#ff8ad0',say:'Stand still for a second and your spells hit 60% harder until you move',d:'M12 20C4 14 3 10 5 7s6-2 7 1c1-3 5-4 7-1s1 7-7 13zM12 8v12'},
  crow:{name:'Crow Feather',col:'#b9c2d6',say:'Every kill brings your next blink one second closer',d:'M4 21C6 12 11 5 20 3c0 9-5 14-13 15M8 16l7-7M11 13l5 0M12 12l0-4'},
};
const RELAT=2,RELEVERY=3; // the first choice comes after round 2, then every third round
const relIcon=id=>`<svg viewBox="0 0 24 24" fill="none" stroke="${RELICS[id].col}" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="${RELICS[id].d}"/></svg>`;
const here=id=>""")
# --- state and saving
r("bareRound:true,tr:{melee:0,bolt:true}})","bareRound:true,tr:{melee:0,bolt:true},relics:[],relR:0,relT:0,still:0,castN:0,again:0,slowT:0,slowCd:0,lanT:0,later:[]})")
r("bonus:S.bonus,won:S.won,tr:S.tr}","bonus:S.bonus,won:S.won,relics:S.relics,relR:S.relR,tr:S.tr}")
r("const pack=()=>S&&!S.down&&(mode==='play'||mode==='pause')","const pack=()=>S&&!S.down&&(mode==='play'||mode==='pause'||mode==='relic')")
r("S.tr={melee:0,bolt:false,...run.s.tr};","S.tr={melee:0,bolt:false,...run.s.tr};S.relics=(Array.isArray(S.relics)?S.relics:[]).filter(k=>RELICS[k]);")
r("maxHp=()=>(100+15","rel=k=>S.relics.includes(k),maxHp=()=>(100+15")
# --- the choice
r("function pause(){if(mode!=='play')return;","""let relAt=0;
const relDue=r=>r>=RELAT&&(r-RELAT)%RELEVERY===0&&S.relR<r;
function offerRelics(){
  const l=Object.keys(RELICS).filter(k=>!rel(k)),o=[];while(o.length<3&&l.length)o.push(l.splice(Math.random()*l.length|0,1)[0]);if(!o.length)return;
  casting=lefting=false;for(const k in keys)keys[k]=false;joy=look=null;$('stick').hidden=true;S.offer=o;
  $('relics').innerHTML=o.map(k=>`<button data-r="${k}" style="--c:${RELICS[k].col}">${relIcon(k)}<span><b>${RELICS[k].name}</b><small>${RELICS[k].say}</small></span></button>`).join('');
  relAt=performance.now();show('relic');$('relic').scrollTop=0;if(locked())document.exitPointerLock();SND.bell();
}
function pickRelic(k){
  if(mode!=='relic'||k&&!S.offer.includes(k))return;S.relR=S.round;
  if(k){S.relics.push(k);const c=RELICS[k].col;puff(P.pos.clone().addScaledVector(fwd(),1.4),new T.Color(c).getHex(),50,4,.2,.9,-1);tone(392,784,.7,.16,'triangle');tone(588,1176,.9,.1,'triangle')}else{S.ess+=750;S.earned+=750;SND.buy()}
  show('play');if(k)banner(RELICS[k].name,'It is yours until you fall');hud();lock();
}
$('relics').onclick=e=>{const b=e.target.closest('[data-r]');if(b&&performance.now()-relAt>650)pickRelic(b.dataset.r)};$('noRelic').onclick=()=>{if(performance.now()-relAt>650)pickRelic()};
const heldList=()=>S&&S.relics.length?S.relics.map(k=>`<li>${relIcon(k)}<span><b>${RELICS[k].name}</b> ${RELICS[k].say}</span></li>`).join(''):'';
function pause(){if(mode!=='play')return;$('held').innerHTML=heldList();""")
r("  if(S.gap>0){S.gap-=dt;if(S.gap<=0)nextRound();return}","  if(S.relT>0&&(S.relT-=dt)<=0&&!S.down){offerRelics();return}\n  if(S.gap>0){S.gap-=dt;if(S.gap<=0)nextRound();return}")
r("{S.gap=6;tone(196,392","{S.gap=6;if(relDue(S.round))S.relT=1.2;tone(196,392")
r("$('win').hidden=m!=='win';","$('win').hidden=m!=='win';$('relic').hidden=m!=='relic';")
r("if(mode==='pause'&&e.code==='KeyP')resume();return}","if(mode==='pause'&&e.code==='KeyP')resume();if(mode==='relic'&&/^Digit[1-3]$/.test(e.code)&&performance.now()-relAt>650)pickRelic(S.offer[e.code[5]-1]||S.offer[0]);return}")
r("(mode==='over'||mode==='win'?.8:.15)","(mode==='over'||mode==='win'||mode==='relic'?.8:.15)")
r("""<section class="screen solid" id="win" hidden>""","""<section class="screen solid" id="relic" hidden>
  <h2>Choose a relic</h2>
  <p>You keep the one you take until this run ends.</p>
  <div id="relics"></div>
  <div class="row"><button id="noRelic" class="quiet">Take 750 essence instead</button></div>
</section>
<section class="screen solid" id="win" hidden>""")
r("""class="quiet">End this run</button></div>""","""class="quiet">End this run</button></div>
  <ul class="held" id="held"></ul>""")
r("""<div class="stats" id="stats"></div>""","""<div class="stats" id="stats"></div><div class="carried" id="carried"></div>""")
r("$('best2').textContent=rec?","$('carried').innerHTML=S.relics.map(k=>`<span>${relIcon(k)}${RELICS[k].name}</span>`).join('');$('best2').textContent=rec?")
r("""<div id="perks"></div>""","""<div id="perks"></div><div id="rels"></div>""")
r("  $('perks').innerHTML=S.perks","  $('rels').innerHTML=S.relics.map(relIcon).join('');\n  $('perks').innerHTML=S.perks")
r("#tiny,#timers{white-space:pre}","""#tiny,#timers{white-space:pre}
#rels{display:flex;gap:4px;margin-bottom:8px}#rels:empty{display:none}#rels svg{width:24px;height:24px;padding:3px;border-radius:50%;background:#1b0a0ecc}
#relics{display:grid;grid-template-columns:repeat(3,1fr);gap:14px;margin:4px 0 20px}
#relics button{display:flex;flex-direction:column;align-items:flex-start;gap:12px;padding:20px;text-align:left;color:var(--bone);background:#3a161c;box-shadow:inset 0 0 0 2px color-mix(in srgb,var(--c) 45%,transparent)}
#relics button:hover{background:#4d1f27;box-shadow:inset 0 0 0 3px var(--c)}#relics svg{flex:none;width:64px;height:64px}#relics b{display:block;font:400 32px/1.05 "Pirata One",Georgia,serif;color:var(--c)}#relics small{display:block;margin-top:6px;font-size:17px;font-weight:500;line-height:1.3}
.held{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,320px),1fr));gap:8px 24px;margin:22px 0 0;padding:0;list-style:none;font-size:16px;line-height:1.3}.held:empty{display:none}.held li{display:flex;gap:10px}.held svg{flex:none;width:26px;height:26px}
.carried{display:flex;flex-wrap:wrap;gap:6px 20px;margin:0 0 22px}.carried:empty{display:none}.carried span{display:flex;align-items:center;gap:6px}.carried svg{width:26px;height:26px}
#hud::after{content:"";position:absolute;inset:0;opacity:0;transition:opacity .35s;box-shadow:inset 0 0 120px 30px #6f9bff}.slowed #hud::after{opacity:.75}.steady .cross i{background:#ff8ad0;box-shadow:0 0 7px #ff8ad0}
@media(max-width:700px) and (orientation:portrait){#relics{grid-template-columns:1fr;gap:10px}#relics button{flex-direction:row;align-items:center;padding:14px}#relics svg{width:52px;height:52px}#relics b{font-size:27px}#relics small{margin-top:3px;font-size:16px}}
@media(max-height:500px) and (orientation:landscape){#relic{padding:12px 24px;justify-content:center}#relic h2{font-size:36px}#relic p{margin:2px 0 8px;font-size:16px}#relics{gap:10px;margin:0 0 10px}#relics button{padding:12px;gap:6px}#relics svg{width:36px;height:36px}#relics b{font-size:24px}#relics small{margin-top:2px;font-size:15px;line-height:1.2}}""")
# --- what they do
r("*(1+.06*up('power'));","*(1+.06*up('power'))*(rel('miser')?1+Math.min(.6,Math.floor(S.ess/1000)*.06):1)*(rel('heart')&&S.still>1?1.6:1);")
r("  if(S.down||(left?S.lcd:S.cd)>0)return false;const c=","  if(S.freeShot)return true;if(S.down||(left?S.lcd:S.cd)>0)return false;const c=")
r("  if(S.mana<c){if(left)","  if(S.mana<c&&rel('blood')&&S.hp>c*.8+12){S.hp-=(c-S.mana)*.8;S.mana=c;S.hurtT=Math.min(S.hurtT,1);puff(tip(),0xff3344,4,1.5,.1,.3)}\n  if(S.mana<c){if(left)")
r("S.lcd=r;S.lk=1}else{S.cd=r;S.kick=1}return true;","S.lcd=r;S.lk=1}else{S.cd=r;S.kick=1;if(rel('mirror')&&++S.castN%5===0){S.again=.09;S.againId=spell().id}}return true;")
r("puff(P.pos,0x7fe6ff,30,3,.2,.5,0);let t=0;","puff(P.pos,0x7fe6ff,30,3,.2,.5,0);if(rel('echo'))echo(P.pos.clone());let t=0;")
r("function blink(){","""function echo(p){ // your own ghost, left standing where you blinked from
  const g=new T.Group();g.position.set(p.x,p.y-.5,p.z);for(let i=0;i<3;i++){const s=glow(0x7fe6ff,1.5-i*.3,g,.7);s.position.y=.6-i*.55}const dmg=roundHp(S.round)+80;
  fxAdd(g,.7,(dt,q)=>{g.scale.setScalar(1+.35*Math.sin((.7-q.t)*22)*(1-q.t));if(Math.random()<.6)puff(g.position,0x7fe6ff,1,2,.12,.3,-2)},()=>blast(g.position.clone(),3.8,dmg,0x7fe6ff))}
function blink(){""")
r("if(o.head)S.crits++;","if(o.head){S.crits++;if(rel('coin')&&!S.down){S.mana=Math.min(maxMana(),S.mana+25);tone(2100,2600,.12,.07,'triangle')}}if(rel('crow'))S.blink-=1;")
r("hiss(900,300,.15,.25);const h=rayZeds(","""hiss(900,300,.15,.25);
  if(rel('salt')){const f=fwd();let n=0;cone(4.2,.3,(z,d,v)=>{n++;hurt(z,(160+S.round*20)*1.6,{melee:true});if(!z.dead)shove(z,v,z.big?4:13)});for(let i=-4;i<=4;i++){const a=i*.16,q=V(f.x*Math.cos(a)-f.z*Math.sin(a),f.y,f.x*Math.sin(a)+f.z*Math.cos(a));puff(P.pos.clone().addScaledVector(q,1.8),0xfff0d0,4,3,.13,.35,1)}if(n){S.shake=Math.max(S.shake,.14);hiss(500,120,.2,.35)}return}
  const h=rayZeds(""")
r("blast(s.p,4.6,s.dmg,0xffd34d);","blast(s.p,4.6,s.dmg,0xffd34d);if(rel('split')&&!s.kid)for(let i=0;i<3;i++){const a=i*2.094+Math.random();S.later.push(['rune',s.p.clone().setY(s.p.y+.3),V(Math.sin(a)*.6,.8,Math.cos(a)*.6).normalize(),7.5,s.dmg*.5,.2,{grav:15,fuse:.55+i*.14,life:9,sz:.55,kid:true}])}")
r("puff(w.pos,0x7fe6ff,6,2,.1)}","puff(w.pos,0x7fe6ff,6,2,.1);if(rel('nail')){puff(chest(z),0xffc48a,16,4,.12,.4,6);hurt(z,z.max*(z.big?.05:.26),{quiet:true})}}")
r("  if(S.hp>0)return;","  if(rel('glass')&&S.hp>0&&S.hp<maxHp()*.35&&!(S.slowCd>0)){S.slowT=5;S.slowCd=30;ring(P.pos,0x8fb4ff,16,1);tone(700,90,1.4,.22,'sine');hiss(2400,200,1.1,.2)}\n  if(S.hp>0)return;")
r("if(stepZed(z,dt))return true;","if(stepZed(z,S.slowT>0?dt*.3:dt))return true;")
r("stepShots(dt);stepCurses(dt);","stepShots(dt);stepCurses(S.slowT>0?dt*.3:dt);stepRelics(dt);")
r("function stepPlay(dt){","""const lan=new T.Group();{const m=new T.MeshStandardMaterial({color:0x8a6a3a,metalness:.8,roughness:.4}),gm=new T.MeshBasicMaterial({color:0x9dffcf});gm.color.multiplyScalar(1.6);const a=(g,y,M=m)=>{const q=new T.Mesh(g,M);q.position.y=y;lan.add(q)};a(new T.CylinderGeometry(.1,.12,.03,6),-.13);a(new T.ConeGeometry(.13,.1,6),.17);a(new T.TorusGeometry(.04,.01,6,12),.25);a(new T.IcosahedronGeometry(.065,1),0,gm);for(let i=0;i<6;i++){const q=new T.Mesh(new T.CylinderGeometry(.008,.008,.26,4),m);q.position.set(Math.sin(i*1.047)*.1,0,Math.cos(i*1.047)*.1);lan.add(q)}glow(0x9dffcf,.9,lan,.6);lan.visible=false;scene.add(lan)}
function stepRelics(dt){
  for(const a of S.later.splice(0))shoot(...a);S.slowT-=dt;S.slowCd-=dt;S.still=Math.hypot(P.vx,P.vz)<.5&&!S.down?S.still+dt:0;const b=document.body.classList;b.toggle('slowed',S.slowT>0);b.toggle('steady',rel('heart')&&S.still>1);
  if(S.again>0&&(S.again-=dt)<=0&&!S.down&&spell().id===S.againId){const c=S.cd;S.freeShot=true;cast();S.freeShot=false;S.cd=c;puff(tip(),0xd9d4ff,10,3,.12,.3)}
  lan.visible=rel('lantern')&&!S.down;if(!lan.visible)return;
  const th=Math.tan(cam.fov*Math.PI/360),D0=2.3,lx=-th*cam.aspect*D0*.62+Math.sin(S.time*.8)*.06,ly=th*D0*.42+Math.sin(S.time*2.1)*.05,sn=Math.sin(P.yaw),cs=Math.cos(P.yaw); // up and to the left, never across the crosshair
  lan.position.lerp(V(P.pos.x+lx*cs-D0*sn,P.pos.y+ly,P.pos.z-lx*sn-D0*cs),lan.position.distanceTo(P.pos)>6?1:Math.min(1,dt*14));lan.scale.setScalar(.8);lan.rotation.z=Math.sin(S.time*3)*.14;
  if((S.lanT-=dt)>0)return;S.lanT=.25;let t=null,D=13;for(const z of zeds)if(!z.dead&&!(z.rise>0)){const v=chest(z).sub(lan.position),d=v.length();if(d<D&&wallDist(lan.position,v.divideScalar(d||1),d)>=d-.4){D=d;t=v}}
  if(t){S.lanT=1.9;tone(620,980,.16,.05,'triangle');shoot('swarm',lan.position.clone(),t,15,35+roundHp(S.round)*.16,.18,{home:true,life:3,sz:.5})}
}
function stepPlay(dt){""")
r("toasts.length=0;toastT=0;","lan.visible=false;document.body.classList.remove('slowed','steady');toasts.length=0;toastT=0;")
r("window.gravewick={","window.gravewick={RELICS,relDue,offerRelics,pickRelic,lan,pauseNow:()=>pause(),")
r("document.addEventListener('pointerlockchange',()=>{","document.addEventListener('pointerlockchange',()=>{if(locked()&&mode!=='play'){document.exitPointerLock();return}")
