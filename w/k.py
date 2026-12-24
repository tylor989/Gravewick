# ================= THE FIGHT ITSELF: ENEMIES REEL, THE STAFF STRIKE MATTERS, BLOWS CAN BE TURNED ASIDE, THE FORGE GIVES POWERS =================
r("function hurt(z,dmg,o={}){","""// every blow that lands shows on the body: the harder it is, the further they reel
function reel(z,dmg){
  if(z.type==='garg'||z.type==='wraith')return;const k=clamp(dmg/z.max*2.2+.12,0,1)*(z.big?.35:1);if(k>(z.fl||0)){z.fl=k;z.fs=Math.random()<.5?-1:1}
  if(!z.big&&dmg>z.max*.3&&S.time-(z.sg||-9)>1.1){z.sg=S.time;z.stun=Math.max(z.stun,.24)}
}
function recoil(z,dt){
  if(z.type==='garg'||z.type==='wraith'||z.rise>0)return;if(z.g.rotation.order!=='YXZ')z.g.rotation.order='YXZ';z.fl=Math.max(0,(z.fl||0)-dt*3.4);const e=z.fl*z.fl*(3-2*z.fl);
  z.g.rotation.x=-e*(z.dog?.22:.42)-(z.par>0?.3*Math.min(1,z.par*3):0);z.g.rotation.z=e*(z.fs||1)*.2;if(z.par>0){z.par-=dt;if(!z.dog)for(const a of z.arms)a.rotation.x=-2.5+Math.sin(S.time*14)*.12}
  // the moment to answer: a glint as the arm goes back
  if(z.atk>.5&&!z.struck&&!z.gl0&&S.time>=(S.parAt||0)){z.gl0=1;const c=chest(z);c.y+=.88*z.scale;c.x+=(P.pos.x-c.x)*.42;c.z+=(P.pos.z-c.z)*.42;puff(c,0xfff2c0,3,.02,z.big?.5:.32,.36,0);tone(z.big?700:1250,z.big?900:1700,.09,.045*place(c)[1],'triangle',place(c)[0])}
  if(!(z.atk>0))z.gl0=0;
}
function hurt(z,dmg,o={}){""")
r("z.hp-=dmg;z.fx.hit.value=1;","z.hp-=dmg;z.fx.hit.value=1;reel(z,dmg);")
r("if(stepZed(z,S.slowT>0?dt*.3:dt))return true;","if(stepZed(z,S.slowT>0?dt*.3:dt)){if(!z.dead)recoil(z,dt);return true}")
r("  z.how=howDies(z,o);","  z.fl=z.par=z.gl0=0;z.how=howDies(z,o);")
# --- the strike
r("const h=rayZeds(P.pos,fwd(),2.3,.35);if(h){hurt(h.z,160+S.round*20,{melee:true});h.z.kx=1;const d=fwd();if(h.z.state==='chase'){h.z.pos.x+=d.x;h.z.pos.z+=d.z}puff(chest(h.z),0xfff0d0,10,4)}}","""const f=fwd(),R=S.staff?2.9:2.4,cs=S.staff?.55:.82;let n=0;
  cone(R,cs,(z,d,v)=>{if(!S.staff&&n)return;n++;hurt(z,strikeDmg(),{melee:true});puff(chest(z),0xfff0d0,10,4);if(!z.dead)shove(z,v,2)});if(n){S.shake=Math.max(S.shake,.1);hiss(500,120,.16,.3)}}""")
r("(160+S.round*20)*1.6,{melee:true}","strikeDmg()*1.5,{melee:true}")
r("via='strike';S.melee=.7;S.kick=2;","S.melee=.7;S.kick=2;parry();moonBlades();via='strike';")
r("function melee(){","""const strikeDmg=()=>Math.max(160+S.round*20,roundHp(S.round)*.5)*(1+.1*S.staff);
function parry(){ // struck just as they swing: the blow is turned aside
  if(S.time<(S.parAt||0))return;const f=fwd();let n=0;for(const z of[...zeds]){if(z.dead||!(z.atk>.45)||z.struck||z.state!=='chase')continue;const dx=z.pos.x-P.pos.x,dz=z.pos.z-P.pos.z,d=Math.hypot(dx,dz)||1;if(n||d>(z.big?4:2.8)||Math.abs(z.pos.y-P.fy)>1.5||(dx*f.x+dz*f.z)/d<.25)continue;
    n++;z.atk=0;z.struck=true;z.stun=Math.max(z.stun,z.type==='boss'?.9:z.big?1:1.2);z.par=z.type==='boss'?.9:z.big?1:1.2;z.cool=Math.max(z.cool||0,1);z.fx.hit.value=1;const c=chest(z).lerp(P.pos,.35);puff(c,0xfff2c0,22,6,.13,.35,4);puff(c,0xffb638,10,4,.16,.4,3);via='';hurt(z,strikeDmg()*(z.big?1:.6),{melee:true,quiet:true})}
  if(!n)return;S.parried=(S.parried||0)+n;S.parAt=S.time+4;S.mana=Math.min(maxMana(),S.mana+12);S.safe=Math.max(S.safe||0,S.time+.2);S.shake=Math.max(S.shake,.2);flash(P.pos.clone().addScaledVector(f,1.2),0xfff2c0,4);tone(2300,1500,.5,.16,'triangle');tone(3450,2900,.35,.07);hiss(6000,2500,.12,.3,3);pop('Turned aside');if(S.parried>=10)chal('parry');
}
function moonBlades(){ // the Moonsilver Staff throws one blade with every strike, the Gravewick throws three
  if(S.staff<2)return;const f=fwd();f.y*=.3;f.normalize();for(const a of S.staff>2?[-.3,0,.3]:[0]){const c=Math.cos(a),s=Math.sin(a),v=V(f.x*c-f.z*s,f.y,f.x*s+f.z*c);shoot('saw',P.pos.clone().addScaledVector(v,.9).setY(P.pos.y-.35),v,26,strikeDmg()*.6,.5,{sz:.7,pierce:99,bounce:0,life:.55,gift:1});const q=last_();q.spin=new T.Mesh(moonG,moonM);q.g.add(q.spin)}tone(900,1900,.2,.06,'triangle');
}
function melee(){""")
r("note:'All spells hit 40% harder, and you can carry three'","note:'Spells hit 40% harder, you can carry three, and your strike sweeps wide'")
r("note:'80% harder in all, and spells cost a quarter less'","note:'80% harder in all, spells cost a quarter less, and every strike throws a blade of moonlight'")
r("note:'Two and a half times the damage, and faster casting'","note:'Two and a half times the damage, faster casting, and every strike throws three blades'")
# --- telling the player
r("  stone:{name:'Stonebreaker',","  parry:{name:'Not Today',say:'Turn aside ten blows in one run by striking as they swing',pay:20},\n  stone:{name:'Stonebreaker',")
r("  if(S.hp<maxHp()*.6&&S.hurtT>.5)tip1('heal'","  if(S.round>1&&zeds.some(z=>z.atk>.5&&!z.dead))tip1('parry',`${padOn?'Press '+padName(1):touch?'Tap Strike':'Press V'} just as an enemy swings to turn the blow aside. It stuns them and gives you mana. Watch for the glint`);\n  if(S.hp<maxHp()*.6&&S.hurtT>.5)tip1('heal'")
r("window.gravewick={","window.gravewick={strikeDmg,parry,")
r("['Strike','hit with your staff']","['Strike','hit with your staff, or turn a blow aside']")
r("['V','strike with your staff']","['V','strike, or turn a blow aside']")
r("[padName(1),'strike with your staff']","[padName(1),'strike, or turn a blow aside']")
