# The Arena, second pass: how he kills you, a face that comes down to yours, his own voice, a cage of tentacles, eyes in the dark
# ---- his voice ----
r("/* ---- how he holds himself ---- */",r"""/* ---- his own voice, made the first time you go down ---- */
const devTalk={
  dvroar:[2,i=>lift(lay([shake_(voice({say:['oaaou','uaoau'][i],d:3,f:i?[58,96,84,60,34]:[70,104,92,48],size:.6,rough:.12,fry:.65,drive:3.4,low:1.2,air:.4,gargle:16,at:.06,re:.4}),31,.45),1],[voice({say:'aao',d:2.5,f:[118,150,128,70],size:.72,rough:.16,fry:.7,drive:3,air:.5,at:.05}),.6,.09],[shriek({d:2.3,f:i?[240,470,390,180]:[300,410,520,210],hz:37,size:.6,two:1.19,cracks:5}),.5,.18],[croak({d:1.1,f:[34,22,9],re:.6}),.8,2.1]),4)],
  dvlaugh:[2,i=>{const L=[];let t=0;for(let k=0;k<6+i;k++){const u=k/6;L.push([voice({say:'ao',d:.34+.05*k,f:[92-34*u,60-22*u],size:.6,rough:.1,fry:.6,drive:3,low:1.1,air:.55,at:.05,re:.6}),1-.35*u,t]);L.push([shriek({d:.2,f:[210-60*u,150-40*u],hz:44,size:.6,cracks:1}),.2,t+.02]);t+=.3+.055*k}L.push([croak({d:1,f:[26,12],re:.7}),.7,t+.1]);return lift(lay(...L),4)}],
  dvtongue:[3,i=>{const a=voice({say:['oieauo','aeoiua','uoaeio'][i],d:2.5,f:[[56,70,50,76,46],[74,52,66,48],[48,62,80,44]][i],size:.66,rough:.14,fry:.7,drive:2.6,air:.75,wet:.5,gargle:7+i*2,env:[.5,1,.35,1,.6,1,.2]}),b=voice({say:['eiuoae','ouaei','iaueo'][i],d:2.6,f:[150,116,170,104],size:.95,rough:.2,fry:.9,air:1.6,env:[.2,1,.4,1,.1]});a.reverse();b.reverse();return lift(lay([a,1],[b,.4,.07]),3.4)}],
  dvbreath:[2,i=>lift(lay([voice({say:i?'uo':'ou',d:1.5,f:[30,44,33],size:.58,rough:.2,fry:.9,air:1.5,wet:.5,gargle:12,at:.4,re:.3}),1],[croak({d:.9,f:[14,30,12],re:.5}),.7,.9]),4)]};
function*devVoices(){for(const n in devTalk){RECIPE[n]=devTalk[n];const b=BANK[n]=BANK[n]||[];while(b.length<devTalk[n][0]){b.push(devTalk[n][1](b.length));yield}}}
/* ---- how he holds himself ---- */""")
r("const sig=sigil(0xb01a0c,33,G,1)","yield*devVoices();const sig=sigil(0xb01a0c,33,G,1)")
r("const bellow=(v=1)=>{say('xroar',v,.5);say('scream',v*.55,.42,{at:.12});","const bellow=(v=1)=>{say('dvroar',v*1.05,.94);say('scream',v*.4,.42,{at:.12});")
r("say('chant',.7,.6);say('xgroan',.9,.45);doing('tents',1.5)","say('dvtongue',1,.95);say('chant',.5,.6);doing('tents',1.5)")
r("say('whisper',.9,.6);play('whisper',{v:.8,rate:.55,wet:.4,pan:rnd(-.8,.8),gap:0});doing('grab',2.1)","play('dvtongue',{v:.75,rate:1.12,wet:.35,pan:rnd(-.8,.8),gap:0});play('whisper',{v:.7,rate:.55,wet:.4,pan:rnd(-.8,.8),gap:0});doing('grab',2.1)")
r("play('xroar',{p:DV.g.position,v:.9,rate:.55,wet:.7,at:.25,gap:0});","play('dvlaugh',{p:DV.g.position,v:1.1,wet:.6,at:.35,gap:0,roll:.05});")
r("say('wyrm',1,.5);say('xroar',1,.45);","say('wyrm',1,.5);say('dvroar',1,.72);")
r("play(pick(['whisper','sob','croak']),{v:S.hor?.5:.25,rate:rnd(.5,.7),","play(pick(['whisper','sob','croak','dvtongue']),{v:S.hor?.5:.25,rate:rnd(.6,.8),")
# ---- he comes down to your height ----
r("(D.lean_=ease1(D.lean_||0,D.lean||0,k))+Math.sin(t*1.3)*.02,","(D.lean_=ease1(D.lean_||0,D.lean||0,k))+.88*(D.stoop||0)+Math.sin(t*1.3)*.02,")
r("if(!S.grab)D.nod=clamp((D.h+3.6-P.pos.y)/Math.max(4,d),0,1)*.75-(D.lean_||0);","if(!S.grab)D.nod=faceYou();")
r("function warnRing(","""function faceYou(){const p=devAt(0,3.6,.6);return clamp(Math.atan2(p.y-P.pos.y,Math.max(1.6,Math.hypot(p.x-P.pos.x,p.z-P.pos.z))),-.3,1)*.9-(DV.lean_||0)-.88*(DV.stoop||0)}
const STOOP={rest:1,after:.9,swipe:1,tents:.7,grab:1,rain:.3,smash:.5,open:.35,inhale:.35,breath:.35,wind:.9,charge:1};
function warnRing(""")
r("z.pos.set(z.x,0,z.z);D.g.position.set(z.x,0,z.z);z.yaw=D.yaw||0;","{const w=A.phase>1&&D.free>.9&&D.h>-1?(STOOP[A.st]||0)*sst(17,11,n)*sst(3.6,6.2,n):0;D.stoop=(D.stoop||0)+(w-(D.stoop||0))*(1-Math.exp(-dt*3.2));if(A.phase>1&&STOOP[A.st]){D.H=2.35-1.15*D.stoop;D.hv=3}}\n  if(A.phase>1&&A.st==='rest'&&n<13&&(A.bz=(A.bz||0)-dt)<0){A.bz=rnd(2.4,3.6);say('dvbreath',.9,1)}\n  if(D.h>0&&frac<.62&&Math.random()<dt*(1.5+5*(1-frac))){const p=devAt(rnd(-.9,.9),rnd(.2,2.6),.75);limbBlood(p,1);if(S.hor&&Math.random()<.12)stain('splat',p.x,0,p.z,rnd(.5,1.1))}\n  z.pos.set(z.x,0,z.z);D.g.position.set(z.x,0,z.z);z.yaw=D.yaw||0;")
r("if(A.phase>1&&d>4.3)go(","if(A.phase>1&&d>7.6)go(")
r("if(A.phase>1&&d<5&&Math.abs(off)<.9","if(A.phase>1&&d<8.1&&!(A.sw>t)&&Math.abs(off)<.9")
r("if(z.atk>.5&&d>3.6)go(3.4,D.yaw)","if(z.atk>.45&&d>6)go(4.2,D.yaw)")
r("begin(A.phase>1&&d<5.2&&","begin(A.phase>1&&d<8.1&&!(A.sw>t)&&")
# ---- a cage of them ----
r("  if(m==='tents'){tip1(","""  if(m==='cage'){D.pose='call';D.gape=.7;D.glow=1;say('dvtongue',1,.85);say('chant',.6,.5);doing('cage',3.1);const a0=rnd(6.283),cx=P.pos.x,cz=P.pos.z,n=Math.min(TN-live,5);for(let i=0;i<n;i++)later(.1+i*.12,()=>{const b=a0+i*1.047,v=V(cx+Math.sin(b)*3.3,0,cz+Math.cos(b)*3.3);if(solidAt(v.x,v.z)||pitD(v.x,v.z)>PR-1)return;const e=sprout(v.x,v.z,'cage');if(e){e.hold=1.1+i*.55;e.n=1}});tip1('cage','They have ringed you in. Slip out through the gap')}
  else if(m==='tents'){tip1(""")
r("if((e.T-=dt)<=0){e.st='sway';e.T=rnd(.95,1.35)}}","if((e.T-=dt)<=0){e.st='sway';e.T=e.hold||rnd(.95,1.35)}}")
r("case'tents':case'grab':","case'tents':case'grab':case'cage':")
r("tents:.7,grab:1,","tents:.7,cage:.8,grab:1,")
r("else l.push('charge','charge','grab');","else l.push('charge','charge','grab','cage');")
r("function sprout(x,z,why){","function sprout(x,z,why){if(A&&A.over)return null;")
# ---- eyes that are not his ----
r("function warnRing(","""function falseEyes(T0){const a0=rnd(6.283),n=6;for(let i=0;i<n;i++){const a=a0+i/n*6.283+rnd(-.3,.3),r=rnd(11,14.5),x=PX+Math.sin(a)*r,z=PZ+Math.cos(a)*r,h=rnd(2.2,4.6),t0=.15+i*.16,t1=T0-.9-(n-i)*.11,w=rnd(.28,.42),ph=rnd(9);const g=new T.Object3D();g.position.set(x,h,z);const l=[-1,1].map(s=>{const e=glow(0xff5a14,1.05,g,1),c=glow(0xffd070,.34,g,1);e.position.x=c.position.x=s*w;return[e,c]});
  fxAdd(g,T0,(dt,f)=>{const t=T0-f.t,o=t>t0&&t<t1&&Math.sin(t*2.1+ph)<.96;g.rotation.y=Math.atan2(P.pos.x-x,P.pos.z-z);for(const p of l)for(const q of p){q.visible=o;q.scale.y=q.scale.x*(.5+.1*Math.sin(t*3+ph))}});}}
function warnRing(""")
r("S.out=A.dark?2.4:1.2;","S.out=A.dark?2.4:1.2;falseEyes(A.dark?3.1:1.9);if(A.dark)play('dvlaugh',{v:.95,rate:.92,wet:.7,at:.3,gap:0});")
# ---- how he kills you ----
r("/* ---- the end of him ---- */",r"""/* ---- the end of you: hauled to his face, and in ---- */
const DOOM={wrap:.5,lift:1.55,held:2.5,bite:3.35,end:4.15};
function doomStart(){const D=DV,z=A.z;S.grab=null;A.over='lost';A.open=0;S.out=0;D.br.visible=false;for(const e of zeds)if(e.type==='tent'&&!e.dead){if(e.st==='crack'){e.step=()=>false;if(e.mark)e.mark.visible=false;endTent(e)}else e.st='down'}
  let q=D.strike.find(q=>!q.busy);if(!q){const e=zeds.find(e=>e.type==='tent');endTent(e);e.step=()=>false;q=e.q}q.busy=true;q.fx.dis.value=0;q.u.tR.value=.9;q.o.visible=true;
  if(D.h<-1.5&&A.phase>1){const a=Math.atan2(PX-P.pos.x,PZ-P.pos.z);z.x=P.pos.x+Math.sin(a)*7;z.z=P.pos.z+Math.cos(a)*7;D.lx=z.x;D.lz=z.z;for(const t of D.tents)t.set=0;D.h=-3;D.hv=5;D.free=1;const p=V(z.x,.3,z.z);puff(p,0xff6a20,50,8,.28,.9,8,6);smoke(p,6,0x2a1410,2.2,1.5,.7);play('boom',{p,v:.9,rate:.6,gap:0})}
  z.x??=PX;z.z??=PZ;D.H=A.phase===1?.75:1.6;let dx=z.x-P.pos.x,dz=z.z-P.pos.z,l=Math.hypot(dx,dz)||1;let tx=z.x,tz=z.z;if(A.phase>1&&l<6.4){let u=dx/l,v=dz/l;tx=P.pos.x+u*6.4;tz=P.pos.z+v*6.4;if(pitD(tx,tz)>14.6){const a=Math.atan2(PX-P.pos.x,PZ-P.pos.z);tx=P.pos.x+Math.sin(a)*6.4;tz=P.pos.z+Math.cos(a)*6.4}dx=tx-P.pos.x;dz=tz-P.pos.z;l=6.4}S.doom={tx,tz,q,x:P.pos.x,z:P.pos.z,y:P.pos.y,ux:dx/l,uz:dz/l,l,n:0,sx:P.pos.x+dx/l*Math.min(l*.6,2.4),sz:P.pos.z+dz/l*Math.min(l*.6,2.4)};play('xwet',{v:1,rate:.6,gap:0});play('screech',{v:.8,rate:.8,wet:.4,gap:0});sting(.8)}
function stepDoom(dt){if(!S.doom)doomStart();const D=DV,z=A.z,o=S.doom,t=S.downT,q=o.q,J=q.J,want=Math.atan2(P.pos.x-z.x,P.pos.z-z.z),st=(k,f)=>{if(o.n===k&&t>=f){o.n++;return true}return false},soft=calm?.25:1;S.fear=0;S.hurtT+=dt*.6;z.x+=(o.tx-z.x)*Math.min(1,dt*9);z.z+=(o.tz-z.z)*Math.min(1,dt*9);
  if(st(0,DOOM.wrap)){play('drag',{v:1,rate:.7,gap:0});play('scrape',{v:.7,rate:.7,gap:0});if(!calm)S.shake=.3}
  if(st(1,DOOM.lift+.15)){play('dvlaugh',{p:z.pos,v:1.2,wet:.5,gap:0,roll:.03});play('xwet',{v:.8,rate:.5,gap:0})}
  if(st(2,DOOM.held+.05)){play('dvroar',{v:1.1,rate:1.1,wet:.3,gap:0});play('scream',{v:.6,rate:.7,wet:.4,gap:0})}
  if(st(3,DOOM.bite-.03)){$('eaten').classList.add('on');play('crack',{v:1,rate:.55,gap:0});play('gib',{v:1,rate:.6,gap:0});play('smash',{v:.5,rate:.5,gap:0});play('squelch',{v:1,rate:.5,at:.3,gap:0});play('crack',{v:.7,rate:.7,at:.42,gap:0});play('dvbreath',{v:.8,at:.35,wet:.2,gap:0});if(S.hor){const f=fwd(),p=P.pos.clone().addScaledVector(f,.4);spray(p,{x:-f.x,z:-f.z},50,2,2.4,.014,1)}if(!calm)S.shake=.6}
  const e=((want-(D.yaw||0))%6.2832+9.4248)%6.2832-3.1416;D.yaw=(D.yaw||0)+e*Math.min(1,dt*5);D.look=0;D.tilt=.22*sst(DOOM.lift,DOOM.held,t)*Math.sin(t*2.2);D.pose='reach';D.tw=0;D.quick=5;D.lean=.3+.12*sst(DOOM.held,DOOM.bite,t);D.stoop=(D.stoop||0)*Math.exp(-dt*2)+(A.phase>1?.5:0)*(1-Math.exp(-dt*2));D.open=1;D.wide=1;D.fire=0;D.gape=t<DOOM.lift?.2:t<DOOM.held?.3+.12*Math.sin(t*9):1.15;D.nod=faceYou();z.pos.set(z.x,0,z.z);D.g.position.set(z.x,0,z.z);D.fx.hit.value=Math.max(0,D.fx.hit.value-dt*6);poseDevil(dt,S.time);
  const h=D.neck.localToWorld(V(0,.02,.55)),near_=ease1(ease1(2.7,1.75,sst(DOOM.lift,DOOM.held,t)),.42,sst(DOOM.bite-.32,DOOM.bite,t)**2),kd=sst(DOOM.wrap,DOOM.lift+.2,t),ku=sst(DOOM.lift-.25,DOOM.held-.15,t),wob=(1-ku)*kd*soft;
  const gx=ease1(o.x,z.x-o.ux*(A.phase===1?5.4:3.6),kd*kd),gz=ease1(o.z,z.z-o.uz*(A.phase===1?5.4:3.6),kd*kd),gy=ease1(o.y,.5,sst(0,DOOM.wrap,t))+Math.abs(Math.sin(t*13))*.05*wob,fx=h.x-o.ux*near_,fz=h.z-o.uz*near_,fy=h.y+.08+Math.sin(t*5)*.03*soft;
  P.pos.set(ease1(gx,fx,ku),ease1(gy,fy,ku),ease1(gz,fz,ku));P.fy=0;const l=D.neck.localToWorld(V(0,.16-.2*sst(DOOM.held,DOOM.bite,t),.5)),ex=l.x-P.pos.x,ez=l.z-P.pos.z,k=Math.min(1,dt*9),y=((Math.atan2(-ex,-ez)-P.yaw)%6.2832+9.4248)%6.2832-3.1416;if(t<DOOM.bite-.15){P.yaw+=y*k;P.pitch+=(Math.atan2(l.y-P.pos.y,Math.max(.3,Math.hypot(ex,ez)))-P.pitch)*k}
  const cx=P.pos.x,cz=P.pos.z,a0=Math.atan2(o.ux,o.uz),yy=P.pos.y;J[0].set(o.sx,-.6,o.sz);J[1].set(ease1(o.sx,cx,.45),Math.max(.25,yy*.45-.3),ease1(o.sz,cz,.45));for(let i=2;i<TJ;i++){const k=(i-2)/(TJ-3),a=a0+3.6-k*7.4,r=ease1(.62,.8,k)-.03*Math.sin(t*12);J[i].set(cx+Math.sin(a)*r,yy-1.05+k*.42,cz+Math.cos(a)*r)}frameT(q,_a.set(0,1,0));
  if(S.hor&&t>DOOM.wrap&&t<DOOM.lift&&Math.random()<dt*14)stain('smear',cx+rnd(-.3,.3),0,cz+rnd(-.3,.3),rnd(.6,1.1));
  if(t>DOOM.end){q.o.visible=false;q.busy=false}}
/* ---- the end of him ---- */""")
r("  if(S.down){S.downT+=dt;if(S.hor){stepDeath(dt)}P.pos.y=P.fy+","  if(S.down&&S.arena){S.downT+=dt;stepDoom(dt);if(S.downT>DOOM.end){gameOver();return}}else if(S.down){S.downT+=dt;if(S.hor){stepDeath(dt)}P.pos.y=P.fy+")
r("S.down?Math.min(S.hor?.16:.5,S.downT*.5):0)","S.down?S.arena?.12*Math.sin(S.downT*3)*(calm?0:1):Math.min(S.hor?.16:.5,S.downT*.5):0)")
r("if(mode==='play'&&S&&S.down&&S.hor&&S.downT>1)","if(mode==='play'&&S&&S.down&&(S.hor||S.arena)&&S.downT>1)")
r("b.toggle('dying',!!(S.down&&S.hor))","b.toggle('dying',!!(S.down&&(S.hor||S.arena)))")
r("function pitClean(){if(!DV)return;","function pitClean(){$('eaten').classList.remove('on');if(!DV)return;DV.stoop=0;DV.tilt=0;")
r("pose:'rest',lean:0,lean_:0,","pose:'rest',stoop:0,tilt:0,lean:0,lean_:0,")
r("function pitOver(){","function pitOver(){$('eaten').classList.remove('on');")
r('<section class="screen solid" id="kit" hidden>','<div id="eaten"></div>\n<section class="screen solid" id="kit" hidden>')
# he watches you as he dies
r("  if(e<3){if(Math.random()<dt*9){const p=devAt(","  D.stoop=(D.stoop||0)+((A.phase>1&&e<3?.75:0)-(D.stoop||0))*Math.min(1,dt*3);if(A.phase>1&&e<3)D.H=1.5;D.nod=e<3?faceYou():.3;\n  if(e<3){if(Math.random()<dt*9){const p=devAt(")
r("D.wide=1;D.lean=-.25;bellow(1.2)","D.wide=1;D.lean=0;bellow(1.2)")
# ---- skulls worth looking at ----
r(",...[0,1,2,3].map(k=>[ball,'#8a7258',(k%2-.5)*.7,2.2+(k>>1)*.75,.74,rnd(.5),0,rnd(-.4,.4),.2,.25,.16])]),mat,g);g.add(m);","]),mat,g);g.add(m);{const l=[];for(let k=0;k<10;k++){if(k===3||k===6)continue;const f=k<5?1:-1,q=skG.clone();q.applyMatrix4(new T.Matrix4().compose(V(((k%5)%2-.5)*.62+rnd(-.08,.08)+(k%5===4?.3:0),1.35+(k%5)*.42,f*.68),new T.Quaternion().setFromEuler(new T.Euler(rnd(-.1,.35),(f<0?3.1416:0)+rnd(-.35,.35),rnd(-.35,.35))),V(1,1,1).multiplyScalar(rnd(1.25,1.6))));l.push(q)}addM(keepK(l),mat,m)}")
r("  for(let i=0;i<5;i++){const a=(i+.5)/5*6.283+.2,x=PX","  const skG=(yield*cv(dvS,[-.2,-.22,-.24],[.2,.24,.26],.042)).toNonIndexed();\n  for(let i=0;i<5;i++){const a=(i+.5)/5*6.283+.2,x=PX")
# ---- what is on the screen ----
r("A.up=true;banner('Abaddon','');","A.up=true;")
r("st:'intro',T:7.4,T0:7.4,","st:'intro',T:met?5.1:7.4,T0:7.4,i1:met,")
r("function newFight(){","let metHim=0;function newFight(){const met=metHim;metHim=1;")
r("body.pit :is(#ess,#round,.saved){display:none}","body.pit :is(#ess,#round,.saved){display:none}#eaten{position:fixed;inset:0;background:#050001;opacity:0;pointer-events:none}#eaten.on{opacity:1;transition:opacity .07s}body.pit #boss div{position:relative}body.pit #boss div:after{content:'';position:absolute;inset:0;background:linear-gradient(90deg,#0000 calc(31% - 1px),#1b0509 0,#1b0509 calc(31% + 2px),#0000 0,#0000 calc(64% - 1px),#1b0509 0,#1b0509 calc(64% + 2px),#0000 0)}body.pit #boss i{background:#e2381c}@media (orientation:landscape){body.pit.touching #toast,body.pit.touching #boss:not([hidden])~#toast{top:auto;bottom:10px;left:84px;right:calc(100% - 500px)}}@media (orientation:landscape) and (max-width:760px){body.pit.touching #boss:not([hidden])~#toast{right:calc(100% - 420px)}}")
r("window.gravewick={","window.gravewick={DOOM,devTalk,falseEyes,")
r("if(d<5.4&&Math.abs(off)<1.15&&!S.down)","if(d<6.5&&Math.abs(off)<1.15&&!S.down)")
r("if(A.st==='rest'&&A.T<=0&&!S.down)swipeStart(z);break;","if(A.st==='rest'&&A.T<=0&&!S.down&&!(A.sw>t))swipeStart(z);break;")
r("function swipeStart(z){","function swipeStart(z){A.sw=S.time+rnd(6,9);")
# ---- never inside one: a limb coming down, or lying there, shoves you to its side ----
r("  const h=q.J[6];e.g.position.set(h.x,","  if(!S.grab&&!S.down&&e.u>.3){const J=q.J,ey=P.pos.y;let bx=0,bz=0,bd=.98;for(let i=1;i<TJ-1;i++){const a=J[i],b=J[i+1],ux=b.x-a.x,uy=b.y-a.y,uz=b.z-a.z,k=clamp(((P.pos.x-a.x)*ux+(ey-a.y)*uy+(P.pos.z-a.z)*uz)/(ux*ux+uy*uy+uz*uz||1),0,1),gx=P.pos.x-a.x-ux*k,gy=(ey-a.y-uy*k)*.8,gz=P.pos.z-a.z-uz*k,g=Math.hypot(gx,gy,gz);if(g<bd){bd=g;bx=gx;bz=gz}}\n    const al=dx*Math.sin(e.a)+dz*Math.cos(e.a),sl_=e.st==='slam'&&al>-.6&&al<6.4;let of=dx*Math.cos(e.a)-dz*Math.sin(e.a);const s=of+(P.vx*Math.cos(e.a)-P.vz*Math.sin(e.a))*.05>=0?1:-1;\n    if(sl_&&Math.abs(of)<1.05||bd<.98&&(e.st==='lie'||e.st==='down')&&al>-.6&&Math.abs(of)<1.05){const m=Math.min(1.05-of*s,dt*11);P.pos.x+=Math.cos(e.a)*s*m;P.pos.z-=Math.sin(e.a)*s*m;if(sl_)e.nud=(e.nud||0)+m;pitPush(P.pos,.5)}\n    else if(bd<.98){const l=Math.hypot(bx,bz)||1,m=Math.min(.98-bd,dt*9);P.pos.x+=bx/l*m;P.pos.z+=bz/l*m;pitPush(P.pos,.5)}}\n  const h=q.J[6];e.g.position.set(h.x,")
r("if(al>-.4&&al<5.4&&of<.85&&!S.down)","const was=Math.max(0,of-(e.nud||0));e.nud=0;if(al>-.4&&al<5.4&&was<.85&&!S.down)")
