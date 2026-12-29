# ---- THE CINDERWORKS, second pass: floors that sound like what they are, and what waits in the furnace ----
# iron rings, wood knocks, casting sand scuffs, for you and for them
r("make('clang',3,","make('ironS',6,()=>{const a=struck(.42,rndv(300,380),[[1,.5,.05],[2.31,.42,.09],[3.87,.3,.11],[5.6,.18,.07]],[1500,1,.012,1.1],1.1),b=new Res().set(150,1);for(let i=0;i<a.length;i++)a[i]=a[i]*.8+b.lp(nz1())*Math.exp(-i/900)*.9;return level(a)});\nmake('sandS',5,()=>crunch(rndv(.16,.22),26,500,2100,1.4,4));\nmake('clang',3,")
r("const SND=","const treadOf=(x,z)=>{const i=I(clamp(at(x),0,GW-1),clamp(at(z),0,GH-1)),k=ROOMS[roomOf[i]]?.floor;return gx[i]||gz[i]?'stone':k==='iron'?'ironS':k==='wood'?'plank':k==='sand'?'sandS':'stone'};\nconst SND=")
r("const big=z.big,s=wint()?'snow':'stone';","const big=z.big,s=wint()?'snow':works()?treadOf(z.pos.x,z.pos.z):'stone';")
r("play(wint()?(y>.5?'plank':'snow'):'stone',{v:run?.26:.17,","play(wint()?(y>.5?'plank':'snow'):works()?treadOf(P.pos.x,P.pos.z):'stone',{v:run?.26:.17,")
# in Horror somebody stands inside the lit furnace, holding the bars. Look too close and it is gone
r("const RITE=[{",r"""const inmate={m:null,at:-1,t:0,cd:9,n:0,st:0},BELLK={cd:14,left:0,t:0};
function jailBody(){const m=new T.Mesh(poseBody(zGeo[0],true,true),new T.MeshBasicMaterial({color:0x0a0201,fog:false}));m.geometry.rotateX(1.5);m.geometry.computeBoundingBox();const b=m.geometry.boundingBox;m.geometry.translate(-(b.min.x+b.max.x)/2,-b.min.y,-(b.min.z+b.max.z)/2);inmate.h=b.max.y-b.min.y;const k=1.72/inmate.h;m.scale.set(k,k,.05/(b.max.z-b.min.z));m.visible=false;WORLDS[2].add(m);inmate.m=m}
const MOUTHS=[[0,6.09,0],[0,-6.09,Math.PI],[5.09,0,Math.PI/2],[-5.09,0,-Math.PI/2]];
function stepInmate(dt){const q=inmate;if(!q.m)return;q.m.visible=false;if(!S.hor||!S.furn||WK.heat<.7||S.fin){q.at=-1;return}
  if(q.at<0){if((q.cd-=dt)>0)return;let b=-1,bd=99;MOUTHS.forEach((o,i)=>{const x=WX+39+o[0]*1.35,z=22+o[1]*1.35,d=Math.hypot(P.pos.x-x,P.pos.z-z);if(d>6.5&&d<17&&d<bd&&!inSight(x,z)&&clearLine(P.pos.x,P.pos.z,x,z)){b=i;bd=d}});if(b<0){q.cd=.6;return}q.at=b;q.t=0;q.st=0}
  const o=MOUTHS[q.at],x=WX+39+o[0],z=22+o[1],fx=WX+39+o[0]*1.35,fz=22+o[1]*1.35,d=Math.hypot(P.pos.x-fx,P.pos.z-fz),see=inSight(fx,fz)&&clearLine(P.pos.x,P.pos.z,fx,fz);q.t+=dt;q.m.visible=true;const sx=o[0]?0:1,side=(P.pos.x-x)*(sx?1:0)+(P.pos.z-z)*(sx?0:1),lean=clamp(side*.05,-.34,.34);
  q.x=(q.x||0)+(lean-(q.x||0))*Math.min(1,dt*1.6);q.m.position.set(x+(sx?q.x:0),.34+.012*Math.sin(S.time*1.7),z+(sx?0:q.x));q.m.rotation.set(0,o[2],q.x*.18);
  if(see&&!q.st){q.st=1;q.t=0;play('whisper',{p:V(fx,1.5,fz),v:.55,wet:.7,gap:0})}
  if(d<4.4&&see||q.st&&q.t>9||!see&&(q.st&&q.t>2.5||d>21)){if(d<4.4&&see){const p=V(fx,1.4,fz);play('clang',{p,v:1,rate:.7,gap:0});play('slam',{p,v:.7,rate:1.1,gap:0});play('xgroan',{p,v:.7,rate:.8,wet:.5,at:.12,gap:0});puff(p,0xff9a30,50,5,.14,.8,3);if(!calm)S.shake=Math.max(S.shake,.26);q.n++}q.at=-1;q.cd=rnd(26,48);q.m.visible=false}}
// and something is still inside the great bell. It only knocks when you are close and the room is quiet
function stepBellKnock(dt){const q=BELLK,x=WX+20,d=Math.hypot(P.pos.x-x,P.pos.z-58);if(!S.hor||S.fin||S.q===99||P.fy>1||S.round<2)return;const p=V(x,1.6,58);
  if(q.left>0){if((q.t-=dt)<0){q.left--;q.t=q.left===1?1.5:.52;play('bell',{p,v:.34,rate:1.7+rnd(-.04,.04),wet:.3,gap:0,vary:0});play('thud',{p,v:.85,rate:.7,gap:0});WK.ring=Math.max(WK.ring||0,.35);if(!q.left){play('xgroan',{p,v:.35,rate:.55,wet:.8,at:.9,gap:0});q.cd=rnd(38,65)}}return}
  if(d<10&&(q.cd-=dt)<0&&zeds.every(z=>z.dead||z.pos.distanceTo(P.pos)>7)){q.left=4;q.t=0}}
const RITE=[{""")
r("{finish.done=1;stock();sinkBodies();","{finish.done=1;stock();sinkBodies();jailBody();")
r("  if(!works()){return}const w=wks(),t=S.time;","  if(!works()){return}stepInmate(dt);stepBellKnock(dt);const w=wks(),t=S.time;")
r("window.gravewick={","window.gravewick={inmate,BELLK,treadOf,")
# the first river now runs round the bell, so it stands between you and three of the room's four windows
r("[24.6,36,50.4,51.6,1,0,10.4]]},","[24.6,36,50.4,51.6,1,0,10.4],[12.4,13.6,51.6,70,0,1,21.4]]},")
r("cold:8,hot:16,rest:32}","cold:11,hot:18,rest:26}")
r("q.t-=dt;q.f+=dt*9;","q.t-=dt;q.f+=dt*15;")
s=s.replace("hurt(z,1e9,{free:true});earn(40)","hurt(z,1e9,{free:true});earn(60)")
