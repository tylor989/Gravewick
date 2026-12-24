# ================= THE ABBEY GROWS: a bell tower, a long stair and a crypt =================
r("{name:'The Crypt',x:23","{name:'The Chantry',x:23")
i=s.index("const ROOMS=[");j=s.index("\n];",i)
s=s[:j]+"""
  // later additions to the Abbey sit east of the old walls, at the end so saved runs keep their numbering
  {name:'The Bell Tower',x:33,z:3,w:9,h:10,tint:0xc4a894},
  {name:'The Long Stair',x:43,z:5,w:2,h:18,tint:0xb39a90},
  {name:'The Crypt',x:38,z:24,w:9,h:11,b:-6,tint:0x9fb8b4,dig:1},"""+s[j:]
r("const hill=(x,z)=>{if(x<84)return 0;","const hill=(x,z,m=mapId)=>{if(!m||x<84)return 0;")
s=s.replace("hill(x,z)-.05+sst","hill(x,z,1)-.05+sst").replace("pines.push([x,hill(x,z)+","pines.push([x,hill(x,z,1)+")
r("const STEP=.6,","const TOWER=16,STAIR=17,CRYPT=18,STEP=.6,")
r("[20,24,5,2,2.4]]))for(let a=x;","[20,24,5,2,2.4]]).concat([[38,3,4,2,2.4],[40,5,2,2,2.4],[40,9,2,4,4.8],[33,11,7,2,4.8],[43,5,2,3,2.4],[43,22,2,1,-6]]))for(let a=x;")
r("const stairs=[];for(","for(let z=29;z<31;z++)for(let x=33;x<38;x++){kind[I(x,z)]=FLOOR;roomOf[I(x,z)]=CRYPT}\nconst stairs=[];for(")
r("[23,26,2,2,0,-1,0]]))\n","[23,26,2,2,0,-1,0]]).concat([[36,3,2,2,1,0,0],[40,7,2,2,0,1,2.4],[33,7,2,4,0,1,0],[43,8,2,2,0,-1,0],[43,17,2,5,0,-1,-6],[33,29,5,2,-1,0,-6]]))\n")
r("k=dz?z+h-1-b:a-x;","k=dx>0?a-x:dx<0?x+w-1-a:dz<0?z+h-1-b:b-z;")
r("// the open battlements","// the open battlements\nfor(let z=0;z<GH;z++)for(let x=32;x<OX;x++){const i=I(x,z);if(kind[i]!==WALL)continue;if(x<=42&&z>=2&&z<=13)tall[i]=13;else if(z===23&&x>41&&x<46)tall[i]=5;else if(z>=24&&x>=33)tall[i]=x<=35?4.6:0}\nconst roofed=i=>roomOf[i]===CRYPT&&i%GW>=36;")
r("[29,23,1,0,1000,2,YARD],...by(","[29,23,1,0,1000,2,YARD],...by(") 
r(".map(d=>[...d.slice(0,5),d[5]+FROST,d[6]+FROST])]",".map(d=>[...d.slice(0,5),d[5]+FROST,d[6]+FROST]),[32,5,0,1,1250,5,TOWER],[42,5,0,1,1000,TOWER,STAIR],[43,23,1,0,1000,STAIR,CRYPT],[32,29,0,1,1250,YARD,CRYPT]]")
r("[32,8,1,0,5],[28,3,0,-1,5]","[31,3,0,-1,5],[28,3,0,-1,5]")
r(".map(w=>[...w.slice(0,4),w[4]+FROST])]",".map(w=>[...w.slice(0,4),w[4]+FROST]),[35,2,0,-1,TOWER],[45,13,1,0,STAIR]]")
r("const fireAt=by(","for(const[x,z]of[[40,27],[44,27],[40,32],[44,32]])prop('vault',x,z,6);const sarcAt=[[39,25],[46,29],[42,33]];for(const[x,z]of sarcAt)prop('sarc',x,z,1.3);\nconst fireAt=by(")
r("const blocksShot=(x,y,z)=>{if(y<.02)return true;const cx=at(x),cz=at(z);","const blocksShot=(x,y,z)=>{const cx=at(x),cz=at(z);")
r("return Math.abs(x)>220||Math.abs(z)>120||y<hill(x,z);","return y<.02||Math.abs(x)>220||Math.abs(z)>120||y<hill(x,z);")
r("if(k===FLOOR)return y<cellH(i,x,z)+.02;","if(k===FLOOR)return y<cellH(i,x,z)+.02||P.fy<-1.5&&y>-.36&&roofed(i);if(y<.02&&k!==PROP&&k!==DOOR)return true;")
r("pp[i*3+1]=Math.max(.03,","pp[i*3+1]=Math.max(Math.min(.03,P.fy+.03),")
# builder
r("for(let x=0;x<34;x++){const k=kind[I(x,z)];if(k===WALL)walls.push([x,z]);","for(let x=0;x<33;x++){const k=kind[I(x,z)];if(k===WALL){if(!(x===32&&z>1&&z<14))walls.push([x,z])}")
r("new T.PlaneGeometry(420,420,1,1),'#3b211d'","(()=>{const s=new T.Shape(),q=(p,a,b,c,d)=>{p.moveTo(a,-b);p.lineTo(c,-b);p.lineTo(c,-d);p.lineTo(a,-d);p.closePath();return p};q(s,-210,-210,210,210);s.holes.push(q(new T.Path(),66,58,72,62),q(new T.Path(),86,34,90,46));return new T.ShapeGeometry(s)})(),'#3b211d'")
r("if(x0>-3&&x0<71&&z>-1&&z<GH*2+1)continue;","if(x0>-3&&x0<97&&z>-1&&z<GH*2+1)continue;")
r("fr.push([port,'#94827a',d.pos.x,0,d.pos.z,0,r],[port2,'#b09c90',d.pos.x,0,d.pos.z,0,r])}","fr.push([port,'#94827a',d.pos.x,d.b0,d.pos.z,0,r],[port2,'#b09c90',d.pos.x,d.b0,d.pos.z,0,r])}")
r("  // great arches across the nave\n","""  // the tower, the long stair and the crypt
  {const W=[],F=[],St=[],cb=[],foot=[],band2=[],mer=[],roof=[],D4=[[1,0],[-1,0],[0,1],[0,-1]],isSt=i=>gx[i]||gz[i],flo=i=>isSt(i)?fh[i]-.6:fh[i],open=k=>k===FLOOR||k===PROP;
    for(let z=1;z<GH;z++)for(let x=32;x<OX;x++){const i=I(x,z),k=kind[i],X=mid(x),Z=mid(z);
      if(k===WALL){if(x===32&&!(z>1&&z<14))continue;const hi=tall[i]?tall[i]+(z>13&&tall[i]>4.7?fbm(x*.5,z*.5,256,2)*.7-.35:0):-.07;let lo=0;for(const[a,b]of D4){const j=I(x+a,Math.min(GH-1,z+b));if(open(kind[j])||kind[j]===DOOR)lo=Math.min(lo,flo(j))}lo-=.3;W.push([X,(hi+lo)/2,Z,0,0,0,1,(hi-lo)/5,1,tn(x,z,rnd(1.15,1.35))]);
        for(const[a,b]of D4){const j=I(x+a,Math.min(GH-1,z+b));if(z+b>=GH||!open(kind[j]))continue;const y=flo(j),px=X+a*1.03,pz=Z+b*1.03,ry=a?Math.PI/2:0;foot.push([px,y+.2,pz,0,ry,0,2.02,.42,.24]);if(!isSt(j))foot.push([px,y+.46,pz,0,ry,0,2.02,.1,.32]);if(hi>10)for(const t of[7.3,12.5])band2.push([px,t,pz,0,ry,0,2.04,.22,.36]);else if(hi>0)band2.push([px,hi-.25,pz,0,ry,0,2.02,.2,.34]);else band2.push([px,-.62,pz,0,ry,0,2.02,.3,.4])}
        if(hi>10){for(const[a,b]of D4)if(!kind[I(x+a,z+b)])for(const t of[5.2,9,12.6])band2.push([X+a*1.05,t,Z+b*1.05,0,a?Math.PI/2:0,0,2.1,.3,.3]);if((x+z)%2===0)mer.push([X,hi+.55,Z,0,0,0,1.7,1.2,1.7])}else if(hi>1&&Math.random()<.6)mer.push([X+rnd(-.5,.5),hi+.05,Z+rnd(-.5,.5),rnd(-.1,.1),rnd(3),0,rnd(.6,1.1),.4,rnd(.6,1)]);continue}
      if(x<33||!k)continue;const y=fh[i];if(roofed(i))roof.push([X,-.22,Z,0,0,0,2.02,.28,2.02]);
      if(isSt(i)){const dx=Math.sign(gx[i]),dz=Math.sign(gz[i]),lo=y-.6,q=Math.min(0,lo);for(let n=0;n<5;n++){const H=lo+(n+1)*.24,o=-.8+n*.4,h=H-q+.2;St.push([X+dx*o,H-h/2-.012,Z+dz*o,0,0,0,dx?.4:2,h,dz?.4:2]);cb.push([X+dx*(o-.17),H-.02,Z+dz*(o-.17),0,dx?Math.PI/2:0,0,2,.06,.1])}continue}
      F.push([X,y,Z,0,0,0,1,1,1,tn(x,z,1.25)]);if(y>0){W.push([X,y/2-.02,Z,0,0,0,1,y/5,1,tn(x,z,1.1)]);for(const[a,b]of D4){const j=I(x+a,z+b);if(!open(kind[j]))continue;const st=isSt(j),h2=st?(gx[j]*a+gz[j]*b?y:fh[j]-.6):fh[j];if(y-h2<.3)continue;const ry=a?Math.PI/2:0;cb.push([X+a*.93,y+.09,Z+b*.93,0,ry,0,2.02,.2,.24]);if(y-h2>2)band2.push([X+a*1.01,y-.3,Z+b*1.01,0,ry,0,2.02,.24,.2])}}}
    const cube=new T.BoxGeometry(2,5,2),pl=new T.PlaneGeometry(2,2),u=new T.BoxGeometry(1,1,1),bk=bake([[u,'#8d7b72']]);pl.rotateX(-Math.PI/2);inst(cube,wallM,W);inst(pl,floorM,F,false);inst(u,wallM,St);inst(u,wallM,mer);inst(u,wallM,roof);inst(bk,mat,foot,false);inst(bk,mat,band2,false);inst(bake([[u,'#a08d82']]),mat,cb,false);
    const fill=(x,z,w,d,a,b)=>{const m=addM(new T.BoxGeometry(w,b-a,d),wallM);m.position.set(x,(a+b)/2,z)};fill(65,12,2,4,5.3,13);fill(85,12,2,4,7.7,13);fill(88,47,4,2,-.7,5);fill(71,5,2,2,5.3,13);fill(72.15,60,.4,4,-.36,4.6);
    const o=[],V6=(x0,x1,z,ax)=>{const R=(x1-x0)/2,c=(x0+x1)/2;o.push([new T.TorusGeometry(R,.2,6,18,Math.PI),'#9aa39c',ax?c:z,-2.55,ax?z:c,0,ax?0:Math.PI/2,0,1,2.05/R,1.6])};
    for(const z of[55,65])for(const[a,b]of[[76,81],[81,89],[89,94]])V6(a,b,z,1);for(const x of[81,89])for(const[a,b]of[[48,55],[55,65],[65,70]])V6(a,b,x,0);
    // bones stacked in the walls
    for(const[x,z,dx,dz]of[[38,26,-1,0],[38,33,-1,0],[46,32,1,0],[46,34,1,0],[40,34,0,1],[44,34,0,1],[41,24,0,-1],[46,24,0,-1]]){const X=mid(x)+dx*.93,Z=mid(z)+dz*.93;for(let r=0;r<3;r++){const y=-5+r*1.05;o.push([box,'#15100f',X,y+.36,Z,0,dx?Math.PI/2:0,0,1.7,.78,.12],[box,'#8a948e',X-dx*.1,y-.07,Z-dz*.1,0,dx?Math.PI/2:0,0,1.85,.12,.4]);for(let n=0;n<5;n++){const t=-.66+n*.33,q=rnd(.13,.17),cx=X-dx*.1+(dz?t:0),cz=Z-dz*.1+(dx?t:0);o.push([ball,pick(['#cbbfa0','#b8ab8c','#d8ceb2']),cx,y+q,cz,0,0,0,q,q*1.05,q*1.1]);for(const e of[-1,1])o.push([ball,'#15100f',cx-dx*q*.88+(dz?e*.055:0),y+q*1.05,cz-dz*q*.88+(dx?e*.055:0),0,0,0,.036])}}}
    // corner spires, the bell frame, and the gatehouse roof
    for(const x of[65,85])for(const z of[5,27])o.push([box,'#7d6c64',x,14.2,z,0,0,0,2.5,2.6,2.5],[cyl(0,1.95,5.2,4),'#4a3a40',x,18.1,z,0,.785],[ball,'#c79a3c',x,20.8,z,0,0,0,.16]);
    for(const z of[13.2,18.8])o.push([box,'#432418',75,11.2,z,0,0,0,19,.5,.46]);o.push([box,'#5d3426',75,11.6,17,0,0,0,.6,.5,14.5],[box,'#432418',71,11.5,20,0,0,0,.34,.36,6.5],[box,'#432418',73,11.5,16,0,0,0,4.4,.36,.34],[cyl(.028,.028,5.6,6),'#b59a6a',71,8.7,23],[ball,'#7a1f26',71,6.3,23,0,0,0,.09,.4,.09],[new T.TorusGeometry(.42,.05,6,18),'#6a5c50',71,11.35,22.7,0,Math.PI/2]);
    for(const z of[13.2,18.8])for(const a of[-1,1])o.push([box,'#5d3426',75+a*8.6,10,z,0,0,a*.6,.3,2.8,.3]);
    const gb=new T.Shape();gb.moveTo(-3.2,0);gb.lineTo(0,2.1);gb.lineTo(3.2,0);gb.closePath();o.push([ext(gb,7.2,.05),'#4a3a40',69.4,4.6,60,0,Math.PI/2],[box,'#a08d82',66,6.95,60,0,0,0,.14,.95,.14],[box,'#a08d82',66,7.1,60,0,0,0,.14,.14,.56]);addBoth(o)}
  // great arches across the nave
""")
r("    if(p.t==='pew'){","""    if(p.t==='vault'){ps.push([cyl(.62,.66,2.6,8),'#8a948e',x,1.9,z,0,.39],[cyl(.95,1.05,.34,8),'#97a29d',x,.17,z,0,.39],[cyl(.78,.88,.26,8),'#8a948e',x,.46,z,0,.39],[cyl(1,.66,.44,8),'#97a29d',x,3.4,z,0,.39],[box,'#8a948e',x,4.7,z,0,0,0,.62,2.3,.62]);for(let a=0;a<3;a++)candle(ps,x+Math.sin(a*2+p.x)*.86,.34,z+Math.cos(a*2+p.x)*.86)}
    if(p.t==='sarc'){ps.push([box,'#5d6664',x,.12,z,0,0,0,1.96,.24,1.96],[box,'#77827e',x,.62,z,0,0,0,1.15,.8,1.9],[box,'#15100f',x,1.0,z,0,0,0,.86,.06,1.6]);for(const a of[-.6,0,.6])for(const e of[-1,1])ps.push([band(.17,.05,.24,.6,.86,.08),'#a3ada8',x+e*.6,0,z+a,0,Math.PI/2]);for(const a of[-1,1])candle(ps,x+a*.8,.24,z+.85)}
    if(p.t==='pew'){""")
# light below ground
r("for(const[x,z]of[[3.45,56],[3.45,64],","for(const[x,z,dx,dz]of[[37,29.6,0,0],[38,31.5,-1,0],[42,24,0,-1],[46,27,1,0],[46,31,1,0],[38,28,-1,0],[42,34,0,1],[44,19,1,0],[43,14,-1,0],[43,22,-1,0],[37,3,0,-1],[41,8,1,0],[33,9,-1,0],[41,11,1,0],[36,12,0,1]]){if(!dx&&!dz)continue;const X=mid(Math.floor(x))+dx*.72,Z=mid(z)+dz*.72,y=groundAt(mid(Math.floor(x)),mid(Math.floor(z)))+2.5,s=glow(0x3fc4ff,2.4,null,.34);s.position.set(X,y+.18,Z);flames.push([X,y,Z,.8,0x4fcaff]);torches.push({p:s.position,s,ph:rnd(9)});sconce.push([box,'#4b4146',X+dx*.14,y-.12,Z+dz*.14,0,0,0,.2+Math.abs(dx)*.2,.08,.2+Math.abs(dz)*.2],[cyl(.17,.09,.22,8),'#4b4146',X,y-.08,Z])}addM(bake(sconce),ironM,WORLDS[0],false);\nfor(const[x,z]of[[3.45,56],[3.45,64],")
r("const candles=[],flames=[],runes=[];","const candles=[],flames=[],runes=[],sconce=[];")
r("['toll',25,12,0,1]","['toll',39,12,0,1]");r("['grasp',14,14,0,-1]","['grasp',46,26,1,0]")
# the great bell and the sarcophagi
r("world.add(bellSw);world=scene}","world.add(bellSw);world=scene}\nconst bigBell=new T.Group();addM(bellG(),ironM,bigBell).scale.setScalar(2.1);bigBell.position.set(75,11.1,16);WORLDS[0].add(bigBell);")
r("bellSw.rotation.z=Math.sin(S.time*4.4)*.5*Math.min(1,S.swing/3);","bellSw.rotation.z=Math.sin(S.time*4.4)*.5*Math.min(1,S.swing/3);bigBell.rotation.z=Math.sin(S.time*3.1)*.42*Math.min(1,S.swing/3);")
r("const forge={type:'forge'","""const rope={type:'rope',pos:V(71,6.1,23),reach:2.4};uses.push(rope);
const SARC_COST=750;
const sarcs=sarcAt.map(([x,z])=>{world=WORLDS[0];const g=new T.Group();g.position.set(mid(x),-4.93,mid(z));addM(bake([[box,'#97a29d',0,.08,0,0,0,0,1.36,.18,2.02],[ball,'#adb7b1',0,.24,.08,0,0,0,.28,.16,.72],[ball,'#adb7b1',0,.28,-.72,0,0,0,.14,.13,.16],[box,'#c4cdc7',0,.42,.05,0,0,0,.06,.05,.95],[box,'#c4cdc7',0,.42,-.2,0,0,0,.34,.05,.06]]),mat,g);world.add(g);world=scene;const u={type:'sarc',pos:V(mid(x),-4.7,mid(z)),reach:2.6,g,r:0,k:0};uses.push(u);return u});
function openSarc(u){u.r=S.round||1;S.sarc=(S.sarc||0)+1;if(S.sarc>=6)chal('grave');const p=V(u.pos.x,-4.7,u.pos.z);SND.boom(p);hiss(200,90,1,.5,.7,0,'lowpass');smoke(p,5,0x6a7a78,1.2,1.4,.5);
  if(Math.random()<.65){puff(p,0x8fffd0,60,5,.2,.9,-1);flash(p,0x8fffd0,5);const a=Math.atan2(P.pos.x-u.pos.x,P.pos.z-u.pos.z);dropItem(V(u.pos.x+Math.sin(a)*1.5,0,u.pos.z+Math.cos(a)*1.5),pick(['mana','insta','double','nuke']))}
  else{SND.no();puff(p,0xff4b3e,60,5,.2,.9,2);banner('Something was still sleeping','You will earn your essence back by putting it down');const big=S.round>=7,n=big?1:3;for(let i=0;i<n;i++){const z=spawnZed(big?'abbot':'zed'),a=i*2.1+Math.atan2(P.pos.x-u.pos.x,P.pos.z-u.pos.z);let x=u.pos.x+Math.sin(a)*1.9,q=u.pos.z+Math.cos(a)*1.9;if(solidAt(x,q)){x=P.pos.x;q=P.pos.z}z.pos.set(x,groundAt(x,q),q);z.rise=1;z.bounty=big?900:300;z.speed=big?z.speed:Math.max(z.speed,3.6);z.g.position.copy(z.pos)}}}
const forge={type:'forge'""")
r("const usable=u=>","const usable=u=>!(u.type==='sarc'&&u.r===(S.round||1))&&!(u.type==='rope'&&(flamesUp.length||S.ropeR===S.round||S.boss||!S.round||S.gap>0))&&")
r("    if(u.type==='fire'){a=","    if(u.type==='rope'){a=`${k}: ring the great bell`;c='Calls the soul flames now, once each round'}\n    if(u.type==='sarc'){a=`${k}: open the sarcophagus, ${SARC_COST}`;c='A relic, or whatever is still sleeping in there'}\n    if(u.type==='fire'){a=")
r("  if(u.type==='fire'){setFire(u,true);","  if(u.type==='rope'){startToll();if(flamesUp.length)S.ropeR=S.round}\n  if(u.type==='sarc'&&pay(SARC_COST))openSarc(u);\n  if(u.type==='fire'){setFire(u,true);")
r("toll:0,tollT:","ropeR:0,sarc:0,toll:0,tollT:")
r("  runeM.color.setHex(","  if(!mapId)for(const u of sarcs){const o=S&&mode!=='title'&&u.r===(S.round||1)?1:0;u.k+=(o-u.k)*Math.min(1,dt*3);u.g.position.x=u.pos.x+u.k*.62;u.g.rotation.z=-u.k*.5;u.g.rotation.y=u.k*.16}\n  runeM.color.setHex(")
r("soulsClear();caul.state=0;","soulsClear();sarcs.forEach(u=>{u.r=0});caul.state=0;")
r("if(z.type==='boss'){S.bonus+=40;","if(z.bounty){earn(z.bounty);z.bounty=0}if(z.type==='boss'){S.bonus+=40;")
r("ph:rnd(9),crowd:0,","bounty:0,ph:rnd(9),crowd:0,")
r("  rites:{name:'Last Rites'","  grave:{name:'Grave Robber',say:'Open six sarcophagi in one run in the Abbey crypt',pay:20},\n  rites:{name:'Last Rites'")
# heights in things written for a flat abbey
r("if(Math.hypot(P.pos.x-q.x,P.pos.z-q.z)>1.5)return true;","if(Math.hypot(P.pos.x-q.x,P.pos.z-q.z)>1.5||Math.abs(P.fy-q.g.position.y)>2)return true;")
r("puff(V(q.x,1.2,q.z),0x7fe0ff,50,5,.22,.8,-1);flash(V(q.x,1.4,q.z),0x7fe0ff,4);","puff(V(q.x,q.g.position.y+1.2,q.z),0x7fe0ff,50,5,.22,.8,-1);flash(V(q.x,q.g.position.y+1.4,q.z),0x7fe0ff,4);")
r("const p=V(P.pos.x,.6,P.pos.z);ring(p,0xffd37a,16,1)","const p=V(P.pos.x,P.fy+.6,P.pos.z);ring(p,0xffd37a,16,1)")
r("z.pos.set(q.x+rnd(-.5,.5),0,q.z+rnd(-.5,.5));z.speed=Math.max(z.speed,3.8);","z.pos.set(q.x+rnd(-.5,.5),q.g.position.y,q.z+rnd(-.5,.5));z.speed=Math.max(z.speed,3.8);")
r("puff(V(q.x,.3,q.z),0x7fe0ff,30,","puff(V(q.x,q.g.position.y+.3,q.z),0x7fe0ff,30,")
r("m.position.set(x,.35,q);let R=1.5","const gy=z.pos.y;m.position.set(x,gy+.35,q);let R=1.5")
r("smoke(V(x,.4,q),6,0x3a2a22","smoke(V(x,gy+.4,q),6,0x3a2a22");r("hit=true;if(clearLine(x,q,","hit=true;if(Math.abs(P.fy-gy)<1.4&&clearLine(x,q,")
r("puff(V(z.pos.x,.15,z.pos.z),0x6a4230","puff(V(z.pos.x,z.pos.y+.15,z.pos.z),0x6a4230");r("smoke(V(z.pos.x,.3,z.pos.z),3,0x3a241c","smoke(V(z.pos.x,z.pos.y+.3,z.pos.z),3,0x3a241c")
r("0xff7a4a,1,.3,.05,2.6,-.15)","P.fy<-3?0x8fd8d0:0xff7a4a,1,.3,.05,2.6,-.15)").__class__
s=s.replace("puff(V(c.x+rnd(-14,14),rnd(.3,5),c.z+rnd(-14,14)),P.fy","puff(V(c.x+rnd(-14,14),c.y+rnd(-1.4,3.4),c.z+rnd(-14,14)),P.fy")
r("w.yard&&yardOpen();","P.fy<-3||w.yard&&yardOpen(); // in the crypt they come up through the floor around you")
r("!ROOMS[roomOf[i]]?.dig)continue;","!ROOMS[roomOf[i]]?.dig||(P.fy<-3)!==(fh[i]<-3)||gx[i]||gz[i])continue;")
r(":mode==='play'&&S.wx>.4?0x5f7890:M().fog)",":mode==='play'&&S.wx>.4?0x5f7890:!mapId&&cam.position.y<-1?0x0c2228:M().fog)")
r("const fsCam=" if False else "with two maps that play differently and","with two maps that play differently and")
r("window.gravewick={","window.gravewick={sarcs,rope,openSarc,")

r("skulls:S.skulls,bonus:","sarc:S.sarc,ropeR:S.ropeR,skulls:S.skulls,bonus:")
r("const groundAt=(x,z)=>{const cx=at(x),cz=at(z);if(cx>=0","let begun=0,deep=0;const groundAt=(x,z)=>{const cx=at(x),cz=at(z);if(begun&&mapAt(cx)!==mapId)return hill(x,z);if(cx>=0")
r("function start(run){audio();","function start(run){begun=1;audio();")
r("[31,30,1,0],[27,34,0,1]]","[31,27,1,0],[27,34,0,1]]")
r("  moon.target.position.set(c.x,0,c.z);","  {const k=mapId?0:clamp((-c.y-.4)/2.6,0,1);if(k!==deep){deep=k;for(const m of[wallM,floorM,mat])m.envMapIntensity=(m.e0=m.e0||m.envMapIntensity)*(1-.88*k);moon.intensity=1.55*(1-k)}}\n  moon.target.position.set(c.x,0,c.z);")
