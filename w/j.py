# ================= THE ALTAR GIVES EVERY SPELL A POWER OF ITS OWN, AND HOUNDS HUNT IN PACKS =================
r("const TIER_COST=[","""// what the altar adds to each spell, on top of the damage. It comes with the first upgrade and grows with the next two
const GIFTS={
  bolt:'Every kill throws off bolts that hunt the next enemy',
  frost:'What it hits is frozen solid, and takes double damage',
  fire:'It leaves the ground burning',
  chain:'Every kill calls a lightning strike down on the body',
  swarm:'Every kill frees another soul to fight for you',
  beam:'The longer you hold it, the hotter it burns',
  rift:'As it closes, a second one opens',
  hex:'When the cursed die, the curse passes to those nearby',
  saw:'Every kill makes it fly further and bounce again',
  barrage:'Every twelfth bolt is a falling star that explodes',
  wyrm:'The burning dead burst when they fall',
  gale:'Whatever it hits lies stunned where it lands',
  storm:'Lightning strikes out of it',
  meteor:'Smaller rocks follow the first',
  grasp:'Everything the hands crush gives you mana',
  toll:'It tolls a fourth time, wider than ever',
  spear:'Every kill bursts into ice and freezes all around it',
  aurora:'Standing in its light heals you',
  avalanche:'Whatever it rolls over is frozen solid',
  ember:'The dead go up in flames and light whoever is near',
  bone:'Every kill bursts into flying splinters',
  needle:'Every kill stuns the ones around it',
};
const TIER_COST=[""")
r("function hurt(z,dmg,o={}){","""let mute=false; // set while a gift is doing the work, so one gift can never set off another
const gf=id=>{if(mute)return 0;const q=S.slots.find(q=>q.id===id);return q?q.tier:0},gdmg=id=>SPELLS[id].dmg*power(S.slots.find(q=>q.id===id)||{tier:0});
const around=(p,R,fn,skip)=>{for(const z of[...zeds])if(!z.dead&&z!==skip){const d=chest(z).distanceTo(p);if(d<R)fn(z,d)}};
const after=f=>{if(S.later.length<24)S.later.push(f)};
function freeze(z,t){z.frz=Math.max(z.frz,t);z.slow=Math.max(z.slow,t);if(!z.big)z.stun=Math.max(z.stun,t*.8)}
function frostNova(p,R,t,dmg){puff(p,0xdff4ff,50,7,.2,.6,6,2);ring(p,0x8fe0ff,R,.5);hiss(6500,1200,.4,.3*place(p)[1],2);around(p,R,z=>{if(dmg)hurt(z,dmg);if(!z.dead)freeze(z,t)})}
const embers=[];
function burnGround(p,n,dmg){const y=groundAt(p.x,p.z),R=1.9+n*.3,old=embers.find(e=>e.f.t>0&&fxs.includes(e.f)&&Math.hypot(e.x-p.x,e.z-p.z)<R*.8&&Math.abs(e.y-y)<1);if(old){old.f.t=2.4+n*.6;return}const g=new T.Group();g.position.set(p.x,y,p.z);const s=sigil(0xff7a2a,R*2,g,.8);s.rotation.x=-Math.PI/2;s.position.y=.05;glow(0xff7a2a,R*2.2,g,.3).position.y=.4;let tk=.2;const T0=2.4+n*.6;
  const me={x:p.x,y,z:p.z};embers.push(me);if(embers.length>12)embers.shift();me.f=fxAdd(g,T0,(dt,q)=>{s.material.opacity=.42*Math.min(1,q.t*1.5);if(Math.random()<dt*34){const a=rnd(6.28),l=Math.sqrt(Math.random())*R;puff(V(p.x+Math.sin(a)*l,y+.1,p.z+Math.cos(a)*l),pick([0xff7a2a,0xffc060,0xe8480e]),1,.7,.24,.6,-3.5)}if((tk-=dt)<0){tk=.4;via='ember';for(const z of[...zeds])if(!z.dead&&Math.abs(z.pos.y-y)<1.5&&Math.hypot(z.pos.x-p.x,z.pos.z-p.z)<R+.3)hurt(z,dmg,{quiet:Math.random()<.6})}},()=>s.material.dispose())}
function pebble(x,z,dmg,wait,n){const y=groundAt(x,z),g=new T.Group(),m=new T.Mesh(rockG,rockM),h=glow(0xff7a2a,2.4,g,.45);m.scale.setScalar(.45);g.add(m);g.position.set(x,y,z);const fall=.55;g.visible=false;
  fxAdd(g,fall+wait,(dt,q)=>{if(q.t>fall)return;g.visible=true;const k=q.t/fall;m.position.set(6*k,22*k+.3,-5*k);h.position.copy(m.position);m.rotation.x+=dt*9;puff(m.position.clone().add(g.position),0xff9a40,2,1,.6,.3,-1)},()=>blast(V(x,y+.5,z),2.5+n*.25,dmg,0xff7a2a))}
function strikeDown(p,R,dmg){arc(V(p.x+rnd(-1.5,1.5),p.y+13,p.z+rnd(-1.5,1.5)),p,0xfff27a,.6,.22,.08);arc(V(p.x,p.y+13,p.z),p,0xffffff,.3,.12,.03);flash(p,0xfff27a,4);hiss(5200,300,.3,.3*place(p)[1],1);ring(p,0xfff27a,R,.35);scorch(p,R*.6);puff(p,0xfff27a,16,5,.16,.35);via='chain';around(p,R,z=>hurt(z,dmg))}
function gift(z,o){ // a kill, and the power it sets off
  if(mute||o.free||S.down)return;const id=via&&GIFTS[via]?via:z.burn>0?['wyrm','ember'].find(k=>gf(k)):'';if(!id)return;const n=gf(id);if(!n)return;const c=chest(z),d=gdmg(id);
  if(id==='bolt')after(()=>{for(let i=0;i<=n;i++){const a=rnd(6.28);shoot('bolt',c.clone(),V(Math.sin(a),.35,Math.cos(a)).normalize(),16,d*.6,.15,{home:true,life:1.6,sz:.42,gift:1})}});
  if(id==='chain')after(()=>strikeDown(c,2+n*.35,d*.8));
  if(id==='swarm')after(()=>{for(let i=0;i<n;i++)shoot('swarm',c.clone(),V(rnd(-1,1),1,rnd(-1,1)).normalize(),15,d*.9,.18,{home:true,life:3,sz:.5,gift:1})});
  if(id==='hex')after(()=>{const l=[];around(c,6+n,(q,D)=>l.push([q,D]),z);l.sort((a,b)=>a[1]-b[1]);via='hex';for(const[q]of l.slice(0,1+n)){const e=chest(q);arc(c,e,0xc06bff,.3,.3,.05);puff(e,0xc06bff,10,3,.15,.4);hurt(q,d*.45)}});
  if(id==='wyrm')after(()=>{via='wyrm';flash(c,0xff7a2a,2.5);puff(c,0xff7a2a,26,6,.26,.5,1);ring(c,0xff7a2a,2+n*.3,.3);hiss(700,120,.25,.3*place(c)[1],.8);around(c,2+n*.3,q=>{q.burn=3;hurt(q,d*(5+n))})});
  if(id==='ember')after(()=>{puff(c,0xff9a3a,24,3,.24,.7,-2);around(c,2.6+n*.4,q=>{q.burn=3;q.bd=Math.max(q.bd,d*.6);arc(c,chest(q),0xff9a3a,.2,.2,.03)},z)});
  if(id==='bone')after(()=>{const k=4+n*2,a0=rnd(6.28);puff(c,0xf0dcae,14,5,.12,.4,6);for(let i=0;i<k;i++){const a=a0+i/k*6.283,v=V(Math.sin(a),rnd(-.06,.06),Math.cos(a)).normalize();shoot('bone',c.clone(),v,34,d*.6,.13,{sz:.22,pierce:1,life:.35,gift:1});const m=new T.Mesh(boneSG,boneSM);m.quaternion.setFromUnitVectors(UP,v);last_().g.add(m)}});
  if(id==='needle')after(()=>{puff(c,0xffe45a,14,5,.13,.3);ring(c,0xffe45a,2.4+n*.4,.3);around(c,2.4+n*.4,q=>{if(!q.big)q.stun=Math.max(q.stun,.6+n*.3)},z)});
  if(id==='spear')after(()=>{via='spear';frostNova(c,2.4+n*.4,1+n*.4,d*.3)});
  if(id==='grasp'){S.mana=Math.min(maxMana(),S.mana+4+n*2);jet(c,P.pos.clone().sub(c).normalize(),12,0x8fff9a,5,.14,.5,1)}
  if(id==='saw'&&shotNow){shotNow.bounce=Math.min(12,shotNow.bounce+1);shotNow.life+=.25+n*.12}
}
let shotNow=null;
function ramp(){const n=gf('beam');if(!n)return 1;S.ramp=S.time-(S.rampAt||-9)<.3?Math.min(1,(S.ramp||0)+.022):0;S.rampAt=S.time;if(S.ramp>.5&&Math.random()<.4)puff(tip(),0xffb040,2,2.5,.14,.3);return 1+S.ramp*(.5+n*.25)}
function hurt(z,dmg,o={}){""")
r("fell(z,o);","fell(z,o);gift(z,o);")
r("for(const a of S.later.splice(0))shoot(...a);","for(const a of S.later.splice(0)){if(typeof a==='function'){mute=true;try{a()}finally{mute=false;via=''}}else shoot(...a)}")
r("const f={g,t,step,end,via};","const f={g,t,step,end,via,mute};")
r("for(const f of l){via=f.via;f.t-=dt;","for(const f of l){via=f.via;mute=f.mute;f.t-=dt;")
r("else fxs.push(f)}via='';\n","else fxs.push(f)}via='';mute=false;\n")
r("  shots=shots.filter(s=>{via=s.id;\n","  shots=shots.filter(s=>{via=s.id;mute=!!s.gift;shotNow=s;\n")
r("scene.remove(s.g);return false}return true});","scene.remove(s.g);return false}return true});mute=false;shotNow=null;")
# each spell's own hook
r("{head:h.head,slow:s.id==='frost'?2.4:0});","{head:h.head,slow:s.id==='frost'?2.4:0});if(s.id==='frost'&&gf('frost')&&!h.z.dead)freeze(h.z,h.z.big?.6:.7+gf('frost')*.4);")
r("if(s.id==='fire')blast(s.p,s.br,s.dmg,s.col);","if(s.id==='fire'){blast(s.p,s.br,s.dmg,s.col);if(gf('fire')){const p=s.p.clone(),n=gf('fire'),d=s.dmg*.16;after(()=>burnGround(p,n,d))}}")
r("hurt(q.z,dmg,{head:q.head});puff(chest(q.z),d.col,3,3,.12,.3)}arc(o,e","hurt(q.z,dmg*hot,{head:q.head});puff(chest(q.z),d.col,3,3,.12,.3)}if(hot>1.2)arc(o,e,0xff9a30,.04,.07,.05*hot);arc(o,e")
r("if(s.id==='beam'){const e=","if(s.id==='beam'){const hot=ramp(),e=")
r("shoot('barrage',q,jig(aimFrom(q,f,h,wd),.016),58,dmg,.13,{sz:.5+s.tier*.1,pierce:1+s.tier});","if(s.tier&&(S.starN=(S.starN||0)+1)%12===0){shoot('fire',q,aimFrom(q,f,h,wd),44,dmg*2.6,.2,{br:2.2+s.tier*.3,sz:1.15,gift:1});tone(1500,500,.16,.08,'triangle')}else shoot('barrage',q,jig(aimFrom(q,f,h,wd),.016),58,dmg,.13,{sz:.5+s.tier*.1,pierce:1+s.tier});")
r("hurt(z,dmg*(1-.5*D/R));shove(z,v,17)})}","hurt(z,dmg*(1-.5*D/R));shove(z,v,17);if(s.tier&&!z.dead)z.stun=Math.max(z.stun,z.big?.6:1.2+s.tier*.4)})}")
r("const r=3.4+s.tier*.4;let tk=0,go=true;","const r=3.4+s.tier*.4;let tk=0,go=true,zap=.5;")
r("      for(let i=0;i<2;i++){const a=rnd(6.28),h=rnd(4),R=.5+h*.4;","      if(s.tier&&(zap-=dt)<0){zap=.6-s.tier*.1;const top=V(p.x,p.y+3.2,p.z),l=[];around(top,8,z=>l.push(z));const z=l.length&&pick(l);if(z){const c=chest(z);arc(top,c,0xbfeaff,.35,.2,.05);puff(c,0xbfeaff,8,4,.13,.3);hiss(4600,900,.14,.16*place(c)[1],3);hurt(z,dmg*2.2)}}\n      for(let i=0;i<2;i++){const a=rnd(6.28),h=rnd(4),R=.5+h*.4;")
r("blast(c,4.7+s.tier*.6,dmg,d.col);","blast(c,4.7+s.tier*.6,dmg,d.col);for(let i=0;i<s.tier+1&&s.tier;i++){const a=rnd(6.28),l=rnd(2.4,4.6),X=x+Math.sin(a)*l,Z=z+Math.cos(a)*l;if(!solidAt(X,Z))pebble(X,Z,dmg*.35,.18+i*.2,s.tier)}")
r("blast(V(x,fy+.6,z),2+R,dmg*(.5+R*.6),d.col,{slow:2})","blast(V(x,fy+.6,z),2+R,dmg*(.5+R*.6),d.col,{slow:2})")
r("hurt(e,dmg*(.6+R*.7),{slow:1.5});","hurt(e,dmg*(.6+R*.7),{slow:1.5});if(s.tier&&!e.dead)freeze(e,1+s.tier*.4);")
r("fxAdd(g,3.1,(dt,q)=>{const e=3.1-q.t;","const TN=s.tier?4:3,TL=.55+TN*.85;fxAdd(g,TL,(dt,q)=>{const e=TL-q.t;")
r("if(n<3&&e>.4+n*.85){","if(n<TN&&e>.4+n*.85){")
r("if(Math.random()<dt*30){const a=rnd(-L,L);","if(s.tier&&!S.down){const a=P.pos.x-cx,b=P.pos.z-cz;if(Math.abs(P.fy-y)<2&&Math.abs(a*ux+b*uz)<1.5&&Math.abs(a*uz-b*ux)<L+.3){S.hp=Math.min(maxHp(),S.hp+dt*(8+s.tier*7));if(Math.random()<dt*20)puff(V(P.pos.x+rnd(-.6,.6),P.fy+rnd(1.4),P.pos.z+rnd(-.6,.6)),0x5dffb4,1,.4,.1,.6,-2)}}\n      if(Math.random()<dt*30){const a=rnd(-L,L);")
r("blast(p,3.5,q.dmg*2,0xff5fc4);scene.remove(q.g);return false}return true})}","blast(p,3.5,q.dmg*2,0xff5fc4);scene.remove(q.g);if(q.tier&&!q.again){const a=rnd(6.28),x=p.x+Math.sin(a)*3,z=p.z+Math.cos(a)*3,ok=!solidAt(x,z,groundAt(p.x,p.z)),at_=V(ok?x:p.x,p.y,ok?z:p.z),o={p:at_,col:0xff5fc4,tier:q.tier,dmg:q.dmg*.7};after(()=>{openRift(o);rifts[rifts.length-1].again=true})}return false}return true})}")
# telling the player
r("c=`Becomes ${SPELLS[s.id].up[s.tier]}`","c=s.tier?`Becomes ${SPELLS[s.id].up[s.tier]}. Hits twice as hard, and its power grows`:`Becomes ${SPELLS[s.id].up[0]}. ${GIFTS[s.id]}`")
r("banner(spName(s),'Your spell burns brighter')","banner(spName(s),s.tier===1?GIFTS[s.id]:s.tier===3?'It can go no further':'Its power grows')")
# --- hounds and wolves arrive as a pack
r("S.spawnT=S.hounds?rnd(.7,1.6):","S.spawnT=S.hounds?rnd(1.9,2.7):")
r("if(S.hounds)spawnZed(mapId?'wolf':'hound');","if(S.hounds){const n=Math.min(S.toSpawn,S.round>=20?3:S.round>=10?2:1);S.toSpawn-=n;for(let i=0;i<=n;i++)spawnZed(mapId?'wolf':'hound');tone(300,520,.7,.09,'triangle');setTimeout(()=>tone(500,260,.9,.08,'triangle'),420)}")
r("window.gravewick={","window.gravewick={GIFTS,gf,")
# --- on a sideways phone the prompt stays clear of the buttons
r(".touching #prompt{top:50%;width:270px}",".touching #prompt{top:50%;width:270px;left:min(50%,100vw - 467px)}")
