# ---- IMPACT: every kind of magic lands with its own sound, and a kill is something you hear ----
r("const get=n=>{const b=BANK[n]","""make('iArc',4,()=>lay([struck(.34,rndv(880,1040),[[1,.6,.05],[2.76,.4,.035],[5.4,.25,.02]],[5200,.9,.008,1]),.55],[bakeS(.22,t=>Math.sin(TAU*(62*t+(1-Math.exp(-t*50))*1.2))*Math.exp(-t*20)),.8]));
make('iFire',4,()=>lay([burstS(.42,1500,1.2,.5),.8],[bakeS(.6,(t,k)=>nz1()*(Math.random()<.02+.05*(1-k)?1.6:.16)*(1-k)**1.6),.5,.03]));
make('iBurn',4,()=>bakeS(rndv(.16,.24),(t,k)=>nz1()*(Math.random()<.09?1.3:.22)*Math.sin(k*3.14)));
make('iVolt',5,()=>{let g=0,p=0;const r=new Res().set(rndv(2600,3600),1.1),f=rndv(92,118);return bakeS(rndv(.2,.32),(t,k)=>{if(Math.random()<.012)g=rndv(.4,1);g*=.9965;p=(p+f/SR)%1;const b=p<.18?1:-.22;return Math.tanh((r.run(nz1()*g*2.2+b*g)+b*g*.7+nz1()*Math.exp(-t*170)*2)*2.4)*(1-k*k)})});
make('iRime',4,()=>lay([crunch(rndv(.14,.2),9,2400,7000,4,9),.8],[struck(.4,rndv(2100,2700),[[1,.4,.07],[1.51,.3,.05],[2.32,.2,.04]],[6800,.8,.01,.8]),.4]));
make('iSoul',4,()=>{const a=rndv(300,380),r=new Res().set(720,6),q=new Res().set(1240,8);let p=0;return bakeS(.5,(t,k)=>{p+=a*(1-.35*k)*(1+.02*Math.sin(t*50))/SR;const x=nz1()*.8+Math.sin(TAU*p)*.4;return Math.tanh((r.run(x)+q.run(x)*.7)*1.8)*hump(k,.06,.7)})});
make('iHex',4,()=>lay([bakeS(.34,(t,k)=>Math.sin(TAU*(120*t-90*t*t))*Math.exp(-t*9)*(1+.7*Math.sin(TAU*33*t))),.8],[flesh(.2,5,200,900),.6,.01],[struck(.3,rndv(410,460),[[1,.4,.06],[1.41,.4,.07],[2.09,.3,.05]],[2400,1,.01,.6]),.4]));
make('iBlade',4,()=>lay([struck(.36,rndv(2900,3500),[[1,.35,.07],[1.34,.3,.06],[1.9,.2,.05]],[7600,.7,.03,.9]),.45],[sweep(.16,[900,3600,1400],1.2,[0,1,0]),.6],[flesh(.24,8,300,1300),.7,.03]));
make('iVoid',3,()=>bakeS(.46,(t,k)=>Math.tanh(Math.sin(TAU*(38*t+60*t*t))*k*k*(1-k)*9+nz1()*k**4*(1-k)*3)));
// something falls, and it does not get up
make('down',5,()=>lay([bakeS(.34,t=>Math.tanh(Math.sin(TAU*(40*t+(1-Math.exp(-t*26))*1.7))*Math.exp(-t*12)*1.8)),1],[crunch(rndv(.1,.16),5,500,1700,3.4,12),.55],[flesh(rndv(.2,.3),8,120,600),.4,.02],[struck(.2,rndv(400,480),[[1,.8,.045],[2.3,.5,.03],[3.7,.3,.02]],[1300,.9,.014,.9],1.8),.85]));
make('pop',4,()=>lay([crunch(.09,5,1500,4600,5,22),.9],[bakeS(.24,t=>Math.tanh(Math.sin(TAU*(58*t+(1-Math.exp(-t*60))*1.9))*Math.exp(-t*17)*2)),.85],[flesh(rndv(.3,.42),13,160,1500),.6,.025],[struck(.16,rndv(520,620),[[1,.8,.03],[2.6,.5,.02]],[2200,.9,.01,.9],1.8),.6]));
make('wallS',4,()=>lay([crunch(rndv(.1,.16),6,700,2600,3,14),.7],[bakeS(.4,(t,k)=>nz1()*(Math.random()<.012?1:0)*(1-k)),.7,.06]));

const get=n=>{const b=BANK[n]""")
# explosions push the wind and the music down for a moment, so they sound larger
r("wet=AC.createGain();conv=","bed=AC.createGain();bed.connect(master);wet=AC.createGain();conv=")
r("musG=AC.createGain();musG.connect(master)","musG=AC.createGain();musG.connect(bed)")
r("b.connect(g);g.connect(master);n.start(0,Math.random())","b.connect(g);g.connect(bed);n.start(0,Math.random())")
r("function audio(){","let bed=null;function duck(k,p){if(!AC||!bed)return;if(p)k*=clamp(1.3-Math.hypot(p.x-P.pos.x,p.z-P.pos.z)/22,0,1);if(k<.05)return;const n=AC.currentTime,g=bed.gain;g.cancelScheduledValues(n);g.setTargetAtTime(1-k,n,.012);g.setTargetAtTime(1,n+.13,.42)}\nfunction audio(){")
r("  boom(p){play('boom',","  boom(p){duck(.55,p);play('boom',")
r("big(p){play('bigboom',","big(p){duck(.8,p);play('bigboom',")
# what each spell sounds like when it lands: [sound, how loud, how often, how much flesh is under it]
r("const SND={\n","""const LAND={bolt:['iArc',.5,.05,.7],barrage:['iArc',.34,.07,.6],frost:['iRime',.5,.07,.5],rime:['iRime',.55,.07,.4],spear:['iRime',.66,.05,.8],avalanche:['iRime',.6,.08,1],fire:['iFire',.44,.07,.6],meteor:['iFire',.5,.08,.6],ember:['iFire',.36,.06,.6],wyrm:['iBurn',.4,.09,.3],beam:['iBurn',.36,.08,.25],blood:['iBurn',.3,.1,.8],
  chain:['iVolt',.44,.05,.35],needle:['iVolt',.32,.06,.5],swarm:['iSoul',.5,.07,.5],shade:['iSoul',.55,.07,.4],toll:['iSoul',.5,.08,.3],aurora:['iSoul',.3,.12,.2],storm:['iSoul',.42,.1,.6],gale:['iSoul',.4,.1,.8],hex:['iHex',.66,.05,.6],saw:['iBlade',.62,.05,.8],bone:['crack',.55,.05,1],rift:['iVoid',.44,.09,.5],grasp:['crack',.5,.09,1],strike:['thud',.7,.05,1]};
const VOLT={chain:1,needle:1},SEAR={fire:1,meteor:1,ember:1,wyrm:1,beam:1,rune:1};
// what the magic leaves on a body: current that keeps crawling, or a slow smoulder
let lings=[];const markOf=z=>lings.find(m=>m.z===z);
function mark(z,dead){const k=VOLT[via]?1:SEAR[via]?2:0;if(!k||z.type==='wraith'||z.fiend||k===2&&!dead)return;let m=markOf(z);if(!m){if(lings.length>(isTouch?7:12))lings.shift();lings.push(m={z,t:0,n:0,k})}m.k=k;m.d=dead;m.t=Math.max(m.t,k===1?dead?1.5:.28:2.6)}
function stepMarks(dt){lings=lings.filter(m=>{m.t-=dt;const z=m.z;if(m.t<=0||z.g&&!z.g.visible||!m.d&&z.dead)return false;if((m.n-=dt)>0)return true;const far=z.pos.distanceTo(P.pos)>26;
  if(m.k===1){m.n=m.d?rnd(.04,.1):rnd(.03,.07);if(far)return true;const y=m.d?Math.max(.5,1.15-(1.5-m.t)*1.1):1.1,w=m.d?.6:.42,l=Math.hypot(P.pos.x-z.pos.x,P.pos.z-z.pos.z)||1,fx=(P.pos.x-z.pos.x)/l*.38,fz=(P.pos.z-z.pos.z)/l*.38,q=()=>V(z.pos.x+fx+rnd(-w,w),z.pos.y+(z.dy||0)+rnd(.12,y*1.45)*z.scale,z.pos.z+fz+rnd(-w,w)),a=q(),b=q();arc(a,b,0xfff6a8,.2,.1,.024);if(Math.random()<.4){arc(b,V(b.x+rnd(-.5,.5),groundAt(b.x,b.z)+.03,b.z+rnd(-.5,.5)),0xffffff,.14,.08,.014);puff(b,0xfff6a8,2,2.4,.06,.3,7)}if(m.d&&Math.random()<.22)play('iVolt',{p:z.pos,v:.16,rate:1.35,gap:.12})}
  else{m.n=rnd(.07,.16);if(far)return true;const p=V(z.pos.x+rnd(-.5,.5),z.pos.y+(z.dy||0)+rnd(.15,.45),z.pos.z+rnd(-.5,.5));puff(p,pick([0xff8a3a,0xe8480e]),1,.3,.07,.8,-1.3);if(Math.random()<.22)smoke(p,1,0x241c1c,.5,1.3,.34,.5);if(Math.random()<.12)play('iBurn',{p:z.pos,v:.13,gap:.2})}return true})}
// a miss: chips and dust off whatever it struck
function strikeWall(s){if(s.id==='fire'||s.id==='rift'||s.id==='rune')return;const d=s.p.distanceTo(P.pos);if(d>34)return;const b=s.v.clone().normalize().multiplyScalar(-.12).add(s.p);puff(b,mapId?0xb8c8d8:0x6f635c,isTouch?3:5,2.6,.055,.55,10,1);if(VOLT[s.id]||Math.random()<.4)puff(b,s.col,3,3.4,.05,.25,6);play('wallS',{p:s.p,v:s.id==='barrage'||s.id==='frost'?.2:.36,gap:.06});if(mapId&&s.id!=='ember')play('iRime',{p:s.p,v:.1,gap:.15})}
const SND={
""")
r("  hit(z){play(z&&z.type==='garg'?'stone':'squelch',{p:z&&z.pos,v:.5,roll:.05,vary:.3,gap:.05});","  hit(z){const l=LAND[via],p=z&&z.pos;if(l)play(l[0],{p,v:l[1],roll:.05,vary:.22,gap:l[2]});play(z&&z.type==='garg'?'stone':'squelch',{p,v:.5*(l?l[3]:1),roll:.05,vary:.3,gap:.05});")
r("crit(z){play('crack',","crit(z){const l=LAND[via];if(l)play(l[0],{p:z&&z.pos,v:l[1]*.8,roll:.05,rate:1.12,gap:l[2]});play('crack',")
r("  die(p,z){play('gib',","  die(p,z,head){play(head?'pop':'down',{p,v:head?.85:.7,roll:.05,vary:.2,gap:.045,wet:.12});const l=LAND[via];if(l)play(l[0],{p,v:l[1]*.7,roll:.06,rate:.86,gap:l[2]});play('gib',")
r("SND.die(c,z);","SND.die(c,z,o.head);mark(z,1);if(!o.free){const e=$('cross');e.className='cross kill'+(o.head?' crit':'');S.hitT=.2}")
# it staggers away from the side you struck
r("bleed(z,dmg,o);if(z.type!=='garg'&&z.type!=='wraith'){","bleed(z,dmg,o);if(o.at&&!z.dog){const e=(o.at.x-z.pos.x)*Math.cos(z.yaw)-(o.at.z-z.pos.z)*Math.sin(z.yaw);if(Math.abs(e)>.06)z.fs=e>0?1:-1}if(VOLT[via])mark(z,0);if(z.type!=='garg'&&z.type!=='wraith'){")
r("else if(s.id!=='rune')puff(s.p,s.col,5,2.5,.1,.3);","else if(s.id!=='rune'){puff(s.p,s.col,5,2.5,.1,.3);if(s.life>0&&!s.hit.size)strikeWall(s)}")
r("stepShots(dt);stepCurses(","stepShots(dt);stepMarks(dt);stepCurses(")
r("function wipe(){","function wipe(){lings=[];")
r("window.gravewick={","window.gravewick={LAND,duck,get lings(){return lings},")
r(".cross.crit i{background:#ffd34d;box-shadow:0 0 8px #ffd34d;height:12px}",".cross.crit i{background:#ffd34d;box-shadow:0 0 8px #ffd34d;height:12px}.cross.kill i{background:#ff4a36;box-shadow:0 0 8px #ff4a36;height:13px;width:3px;animation:kl .2s ease-out}.cross.kill.crit i{background:#ffb02e;box-shadow:0 0 9px #ff4a36}@keyframes kl{0%{opacity:1;top:-6px}100%{opacity:.7;top:0}}@media (prefers-reduced-motion:reduce){.cross.kill i{animation:none}}")
r(".dread .cross.crit i{background:#c9b8a4;box-shadow:none}",".dread .cross.crit i{background:#c9b8a4;box-shadow:none}.dread .cross.kill i{background:#8e1a10;box-shadow:none}")
