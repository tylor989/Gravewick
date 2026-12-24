# ---------- map data
i=s.index("  {name:'The Great Hall',x:OX+10");j=s.index("];\nconst FROST=7")
s=s[:i]+"""  {name:'The Courtyard',x:OX+9,z:24,w:16,h:11,dig:1},
  {name:'The Great Hall',x:OX+10,z:12,w:14,h:11,dig:1,wood:1},
  {name:'The Throne Room',x:OX+10,z:2,w:14,h:9,b:2.4},
  {name:'The Barracks',x:OX+2,z:16,w:7,h:7,wood:1},
  {name:'The Armoury',x:OX+25,z:16,w:7,h:7,wood:1},
  {name:'The Snow Chapel',x:OX+2,z:2,w:7,h:13,b:2.4,dig:1},
  {name:'The Ramparts',x:OX+25,z:2,w:7,h:13,b:2.4,dig:1},
  {name:'The Frozen Mere',x:OX+2,z:24,w:6,h:11},
  {name:'The Kennels',x:OX+26,z:24,w:6,h:11,wood:1},
"""+s[j:]
r("{name:'The Graveyard',x:2,z:24,w:30,h:11,tint:0xb9a595}","{name:'The Graveyard',x:2,z:24,w:30,h:11,tint:0xb9a595,dig:1}")
r("start:[33+OX*2,44],cam:[33.6+OX*2,1.9,47.6],caul:[OX+28,26],altar:[OX+16,4],forge:[OX+28,17]","start:[34+OX*2,66.6],cam:[25+OX*2,1.7,67.5],caul:[OX+4,30],altar:[OX+11,9],forge:[OX+27,21]")
r("wake:'Never stand still: ice erupts under your feet'","wake:'Bait his charge into a wall to stun him'")
r("skulls:[[OX+14,6.55,16,0,0],[OX+3,3.72,3,.3,0],[OX+24,1.62,12,0,0],[OX+30,.5,29,-.3,.75],[OX+26,1.18,4,-.6,.35]]","skulls:[[OX+3,3.8,2,0,-.4],[OX+32,4.95,8,0,0],[OX+19,1.2,19,.6,0],[OX+16,1.42,29,-.35,-.5],[OX+31,1.62,25,-.2,-.15]]")
r("ROOMS.forEach((r,i)=>{for(let z=r.z;","""// height: every cell has a floor level, and stairs slope across theirs
const STEP=.6,fh=new Float32Array(GW*GH),gx=new Float32Array(GW*GH),gz=new Float32Array(GW*GH),icy=new Uint8Array(GW*GH);
ROOMS.forEach((r,i)=>{for(let z=r.z;""")
r("kind[I(x,z)]=FLOOR;roomOf[I(x,z)]=i}});","""kind[I(x,z)]=FLOOR;roomOf[I(x,z)]=i;fh[I(x,z)]=r.b||0}});
for(const[x,z,w,h,H]of by([[10,12,14,2,2.4],[10,14,2,4,2.4],[22,14,2,4,2.4],[2,16,7,1,2.4],[25,16,7,1,2.4],[13,2,8,2,3.6],[2,2,7,2,3.6],[30,2,2,13,3.6],[29,31,3,4,1.2],[9,24,5,2,2.4],[20,24,5,2,2.4]]))for(let a=x;a<x+w;a++)for(let b=z;b<z+h;b++)fh[I(a,b)]=H;
const stairs=[];for(const[x,z,w,h,dx,dz,low]of by([[16,14,2,2,0,-1,0],[10,18,2,2,0,-1,0],[22,18,2,2,0,-1,0],[4,17,2,2,0,-1,0],[28,17,2,2,0,-1,0],[15,4,4,1,0,-1,2.4],[4,4,2,1,0,-1,2.4],[29,8,1,2,1,0,2.4],[28,32,1,2,1,0,0],[9,26,2,2,0,-1,0],[23,26,2,2,0,-1,0]]))
  for(let a=x;a<x+w;a++)for(let b=z;b<z+h;b++){const i=I(a,b),k=dz?z+h-1-b:a-x;fh[i]=low+1.2*k+.6;gx[i]=dx*.6;gz[i]=dz*.6;stairs.push([a,b,dx,dz,low+1.2*k])}
for(let z=25;z<34;z++)for(let x=3;x<7;x++)icy[I(OX+x,z)]=1;for(let z=27;z<33;z++)for(let x=12;x<22;x++)if(((x-16.5)/3.7)**2+((z-29.5)/2.6)**2<1)icy[I(OX+x,z)]=1;for(let z=6;z<9;z++)for(let x=14;x<20;x++)icy[I(OX+x,z)]=1;
const cellH=(i,x,z)=>fh[i]+gx[i]*(x-mid(i%GW))+gz[i]*(z-mid(i/GW|0));
const hill=(x,z)=>{if(x<84)return 0;const t=clamp((33-z)/8,0,1);return 2.4*t*t*(3-2*t)}; // the land outside climbs with the castle
const groundAt=(x,z)=>{const cx=at(x),cz=at(z);if(cx>=0&&cz>=0&&cx<GW&&cz<GH){const i=I(cx,cz),k=kind[i];if(k===FLOOR||k===DOOR||k===PROP)return cellH(i,x,z)}return hill(x,z)};""")
r("if(n){kind[I(x,z)]=WALL;tall[I(x,z)]=5}}","if(n){let m=0;for(let a=-1;a<2;a++)for(let b=-1;b<2;b++)if(kind[I(x+a,z+b)]===FLOOR)m=Math.max(m,fh[I(x+a,z+b)]);kind[I(x,z)]=WALL;tall[I(x,z)]=5+m}}\nfor(let z=6;z<11;z++)tall[I(OX+32,z)]=4.6; // the open battlements")
i=s.index("...by([[9,17,0,1,750,0,1],[24,17");j=s.index(".map(d=>[...d.slice(0,5),d[5]+FROST")
s=s[:i]+"...by([[16,23,1,0,750,0,1],[8,29,0,1,1000,0,7],[25,29,0,1,1000,0,8],[9,20,0,1,1000,1,3],[24,20,0,1,1000,1,4],[16,11,1,0,1250,1,2],[9,13,0,1,1000,1,5],[24,13,0,1,1000,1,6],[4,15,1,0,1000,3,5],[28,15,1,0,1000,4,6],[4,23,1,0,1000,3,7],[28,23,1,0,1000,4,8],[9,5,0,1,1250,2,5],[24,5,0,1,1250,2,6]])"+s[j:]
r("open:false,pos:V(mid(x)+ax,1.4,mid(z)+az)}));","open:false,b0:Math.max(fh[I(x+az,z+ax)],fh[I(x-az,z-ax)]),pos:V(mid(x)+ax,1.4,mid(z)+az)}));\nfor(const d of doors){d.pos.y+=d.b0;for(const k of[0,1])fh[I(d.x+d.ax*k,d.z+d.az*k)]=d.b0}")
r("tall[i]=open?0:5}};","tall[i]=open?0:5+d.b0}};")
i=s.index("...by([[12,25,0,1,0],[15,25");j=s.index(".map(w=>[...w.slice(0,4),w[4]+FROST])]\n")
s=s[:i]+"...by([[11,35,0,1,0],[15,35,0,1,0],[19,35,0,1,0],[23,35,0,1,0],[1,18,-1,0,3],[1,20,-1,0,3],[32,18,1,0,4],[32,20,1,0,4],[1,6,-1,0,5],[1,11,-1,0,5],[5,1,0,-1,5],[32,4,1,0,6],[32,12,1,0,6],[27,1,0,-1,6],[12,1,0,-1,2],[21,1,0,-1,2],[1,27,-1,0,7],[1,32,-1,0,7],[4,35,0,1,7],[32,27,1,0,8],[32,33,1,0,8],[28,35,0,1,8]])"+s[j:]
r("kind[I(x,z)]=WIN;return{m:mapAt(x),","kind[I(x,z)]=WIN;const b0=fh[I(x,z)]=fh[I(x-dx,z-dz)];return{b0,m:mapAt(x),")
r("planks:5,pos:V(mid(x),1.5,mid(z))","planks:5,pos:V(mid(x),1.5+b0,mid(z))")
r("props.push({t,x,z,h,r})};","props.push({t,x,z,h,r,b:fh[I(x,z)]});tall[I(x,z)]+=fh[I(x,z)]};")
i=s.index("for(const[t,x,z,h]of by([[14,16]");j=s.index("const solidAt=")
s=s[:i]+"""const fireAt=by([[12,31],[21,29],[16,19],[5,20],[30,21],[22,8],[7,6],[27,10],[6,26],[28,27]]);
for(const[t,h,l]of[['post',7,[[13,16],[20,16],[13,21],[20,21]]],['table',1,[[14,19],[15,19],[18,19],[19,19]]],['bunk',1.8,[[8,18],[2,19],[7,22],[2,17]]],['crate',1.4,[[25,17],[31,17],[25,2],[26,14],[31,25],[26,34],[24,33],[9,34]]],['icecol',6,[[13,8],[20,8]]],['pew',1,[[3,9],[6,9],[3,11],[6,11]]],['pine',6,[[2,34],[7,34],[13,34],[21,34]]],['cage',2.2,[[26,25],[31,31]]],['throne',3,[[16,2]]],['cauldron',1.4,[[4,30]]],['altar',1.2,[[11,9]]],['forge',1.3,[[27,21]]],['statue',4,[[16,29]]]])for(const[x,z]of by(l))prop(t,x,z,h);
for(const[x,z]of[[17,29],[16,30],[17,30]]){kind[I(OX+x,z)]=PROP;tall[I(OX+x,z)]=4}for(const[x,z]of fireAt)prop('brazier',x,z,1.1);
"""+s[j:]
# ---------- height aware rules
i=s.index("const solidAt=");j=s.index("const posts=[];")
s=s[:i]+"""// given the feet's height, a floor that is too high to step onto counts as solid
const solidAt=(x,z,y)=>{const cx=at(x),cz=at(z);if(cx<0||cz<0||cx>=GW||cz>=GH)return true;const i=I(cx,cz);return kind[i]!==FLOOR||y!==undefined&&cellH(i,x,z)>y+STEP};
const blocksShot=(x,y,z)=>{if(y<.02)return true;const cx=at(x),cz=at(z);if(cx<0||cz<0||cx>=GW||cz>=GH)return Math.abs(x)>220||Math.abs(z)>120||y<hill(x,z);const i=I(cx,cz),k=kind[i];if(k===FLOOR)return y<cellH(i,x,z)+.02;if(k===WIN){const b=fh[i];return y<b+1||y>b+3.2&&y<tall[i]}return y<tall[i]||k===VOID&&y<hill(x,z)};
"""+s[j:]
r("function pushOut(p,r){\n","function pushOut(p,r,y=p.y){\n  y=Math.max(y,groundAt(p.x,p.z))+STEP;\n")
r("if(x<0||z<0||x>=GW||z>=GH||kind[I(x,z)]===FLOOR)continue;\n    const nx=clamp(p.x,x*2,x*2+2),nz=clamp(p.z,z*2,z*2+2),","if(x<0||z<0||x>=GW||z>=GH)continue;\n    const nx=clamp(p.x,x*2,x*2+2),nz=clamp(p.z,z*2,z*2+2);if(kind[I(x,z)]===FLOOR&&cellH(I(x,z),nx,nz)<=y)continue;const ")
r("const flow=new Int16Array(GW*GH);let flowCell=-1;","// can you walk from one cell to the next? down is always fine, up only if the step is small\nconst walk=(i,j)=>{if(kind[j]!==FLOOR)return false;const x=(mid(i%GW)+mid(j%GW))/2,z=(mid(i/GW|0)+mid(j/GW|0))/2;return cellH(j,x,z)-cellH(i,x,z)<=STEP};\nconst flow=new Int16Array(GW*GH);let flowCell=-1;")
r("if(kind[n]===FLOOR&&flow[n]<0){","if(kind[n]===FLOOR&&flow[n]<0&&walk(n,c)){")
r("  for(let i=1;i<n;i++){const x=ax+dx*i/n,z=az+dz*i/n;if(solidAt(x+ox,z+oz)||solidAt(x-ox,z-oz))return false}return true;","  let h=groundAt(ax,az);for(let i=1;i<=n;i++){const x=ax+dx*i/n,z=az+dz*i/n;if(i<n&&(solidAt(x+ox,z+oz,h)||solidAt(x-ox,z-oz,h)))return false;const g=groundAt(x,z);if(g>h+STEP)return false;h=g}return true;")
r("const mount=(cx,cz,dx,dz,o=.8)=>({x:mid(cx)+dx*o,z:mid(cz)+dz*o,","const mount=(cx,cz,dx,dz,o=.8)=>({x:mid(cx)+dx*o,y:fh[I(Math.floor(cx),cz)],z:mid(cz)+dz*o,")
r("d.mesh.position.set(d.pos.x,0,d.pos.z)","d.mesh.position.set(d.pos.x,d.b0,d.pos.z)")
# buyables
i=s.index("...by([['frost',10,15,-1,0]");j=s.index("]){world=WORLDS[mapAt(x)];\n  const s=SPELLS[id]")
s=s[:i]+"...[['frost',9,32,-1,0],['bone',24,32,1,0],['spear',12,22,0,1],['swarm',12,12,0,-1],['chain',21,12,0,-1],['hex',10,7,-1,0],['saw',2,21,-1,0],['barrage',31,22,1,0],['aurora',8,9,1,0],['avalanche',25,9,-1,0],['wyrm',26,31,-1,0]].map(([i,x,...q])=>[i,x+OX,...q])"+s[j:]
r("b.position.set(m.x,1.7,m.z);b.rotation.y=m.ry;const g=glow(s.col","b.position.set(m.x,1.7+m.y,m.z);b.rotation.y=m.ry;const g=glow(s.col")
r("q.position.set(m.x+dx*.3,1.7,m.z+dz*.3)","q.position.set(m.x+dx*.3,1.7+m.y,m.z+dz*.3)")
r("uses.push({type:'tome',id,pos:V(m.x,1.3,m.z),bob:b,sig:q});","uses.push({type:'tome',id,pos:V(m.x,1.3+m.y,m.z),bob:b,by:m.y,sig:q});")
r("['phoenix',OX+10,20,-1,0],['quick',OX+4,20,0,1],['stone',OX+30,14,0,-1],['swift',OX+19,12,0,1],['well',OX+24,5,-1,0]]","['phoenix',OX+2,29,-1,0],['quick',OX+8,19,1,0],['stone',OX+25,18,-1,0],['swift',OX+2,8,-1,0],['well',OX+31,29,1,0],['hearth',OX+21,22,0,1]]")
r("b.position.set(m.x,0,m.z);b.rotation.y=m.ry;const o=addM(bottle","b.position.set(m.x,m.y,m.z);b.rotation.y=m.ry;const o=addM(bottle")
r("g.position.set(m.x,1.3,m.z);posts.push({x:m.x,z:m.z,r:.55});uses.push({type:'perk',id,pos:V(m.x,1.2,m.z)});","g.position.set(m.x,1.3+m.y,m.z);posts.push({x:m.x,z:m.z,r:.55});uses.push({type:'perk',id,pos:V(m.x,1.2+m.y,m.z)});")
r("pos:V(w.pos.x-w.dx*1.2,1.3,w.pos.z-w.dz*1.2)","pos:V(w.pos.x-w.dx*1.2,1.3+w.b0,w.pos.z-w.dz*1.2)")
# effects that sat on a flat floor
r("if(p.y>2.4||solidAt(p.x,p.z))return;const k=marks[mkI++%20];","const g=groundAt(p.x,p.z);if(p.y-g>2.4||solidAt(p.x,p.z))return;const k=marks[mkI++%20];k.m.position.y=g+.012+(mkI%20)*.0006;")
r("m.position.set(p.x,Math.max(.08,p.y),p.z);","m.position.set(p.x,Math.max(groundAt(p.x,p.z)+.08,p.y),p.z);")
i=s.index("  const o=[];let far=null,fd=0;for(let cz=24");j=s.index("puff(V(z.pos.x,.15,z.pos.z),0x6a4230,26")
s=s[:i]+"""  const o=[];let far=null,fd=0;for(let i=0;i<flow.length;i++){if(flow[i]<0||kind[i]!==FLOOR||!ROOMS[roomOf[i]]?.dig)continue;const c=[i%GW,i/GW|0],d=Math.hypot(mid(c[0])-P.pos.x,mid(c[1])-P.pos.z);if(d>9&&d<26)o.push(c);if(d>fd){fd=d;far=c}}
  const c=o.length?pick(o):fd>6?far:null;if(!c)return false;z.state='chase';z.rise=1;z.far=0;z.lx=null;z.direct=false;z.pos.set(mid(c[0])+rnd(-.4,.4),0,mid(c[1])+rnd(-.4,.4));z.pos.y=groundAt(z.pos.x,z.pos.z);if(mapId){const q=V(z.pos.x,z.pos.y+.2,z.pos.z);puff(q,0xcfe4ff,30,3.5,.22,.9,7);smoke(q,3,0xa9bccf,1.1,1.3,.5);return true}"""+s[j:]
r("const yardOpen=()=>","const DIG=.4; // in Winterhold, this share of the dead claw up out of the snow\nconst digs=w=>mapId?Math.random()<DIG:w.yard&&yardOpen();\nconst yardOpen=()=>")
r("if(!(win.yard&&yardOpen()&&rise(z)))puff(V(z.pos.x,.3,z.pos.z),0x5a2a20,14,2,.3,.8,3,2)}","if(!((!mapId||!z.big)&&digs(win)&&rise(z))){z.pos.y=groundAt(z.pos.x,z.pos.z);puff(V(z.pos.x,z.pos.y+.3,z.pos.z),mapId?0x9fb8d0:0x5a2a20,14,2,.3,.8,3,2)}}")
r("else{const p=openCell();z.state='chase';z.pos=V(p.x,0,p.z);const c=V(p.x,1,p.z);","else{const p=openCell();z.state='chase';z.pos=V(p.x,groundAt(p.x,p.z),p.z);const c=V(p.x,z.pos.y+1,p.z);")
r("arc(V(p.x+rnd(-2,2),16,p.z+rnd(-2,2)),c,0xbff4ff,.7,.25,.09);","if(mapId){smoke(c,9,0xb4c8dc,2.4,1.5,.6);puff(c,0xdcecff,70,7,.24,.9,5);hiss(500,2600,.7,.4*place(c)[1],1)}else{arc(V(p.x+rnd(-2,2),16,p.z+rnd(-2,2)),c,0xbff4ff,.7,.25,.09);")
r("hiss(3000,200,.4,.4*place(c)[1],1)}\n","hiss(3000,200,.4,.4*place(c)[1],1)}}\n")
r("burst(c.clone().setY(1),1,o.self)","burst(c.clone().setY(z.pos.y+1),1,o.self)")
r("if(d<3.3&&clearLine(p.x,p.z,P.pos.x,P.pos.z))","if(d<3.3&&Math.abs(p.y-1-P.fy)<1.8&&clearLine(p.x,p.z,P.pos.x,P.pos.z))")
r("m.position.set(z.pos.x,.07,z.pos.z);const T0","m.position.set(z.pos.x,z.pos.y+.07,z.pos.z);const T0")
r("if(Math.abs(a.pos.x-b.pos.x)>2.4||","if(Math.abs(a.pos.y-b.pos.y)>1.2||Math.abs(a.pos.x-b.pos.x)>2.4||")
r("if(z.state==='chase'){if(solidAt(z.pos.x,z.pos.z)){","if(z.state==='chase'){if(solidAt(z.pos.x,z.pos.z,z.pos.y)){")
r("d=Math.hypot(dx,dz);if(d<z.near&&d>.001){","d=Math.hypot(dx,dz);if(d<z.near&&d>.001&&Math.abs(z.pos.y-P.fy)<1.6){")
r("solidAt(z.pos.x,z.pos.z)&&!solidAt(z.lx,z.lz)){z.pos.x=z.lx","solidAt(z.pos.x,z.pos.z,z.pos.y)&&!solidAt(z.lx,z.lz,z.pos.y)){z.pos.x=z.lx")
r("g.position.y=.12*k+z.lift;","g.position.y=z.pos.y+.12*k+z.lift;")
r("puff(V(z.pos.x+rnd(-.5,.5),.3,z.pos.z+rnd(-.5,.5)),0xff6a2a,","puff(V(z.pos.x+rnd(-.5,.5),z.pos.y+.3,z.pos.z+rnd(-.5,.5)),mapId?0x8fd0ff:0xff6a2a,")
r("g.position.set(z.pos.x,-2*z.scale*k*k,z.pos.z)","g.position.set(z.pos.x,z.pos.y-2*z.scale*k*k,z.pos.z)")
r("puff(V(z.pos.x+rnd(-.4,.4),.1,z.pos.z+rnd(-.4,.4)),0x6a4230,","puff(V(z.pos.x+rnd(-.4,.4),z.pos.y+.1,z.pos.z+rnd(-.4,.4)),mapId?0xcfe4ff:0x6a4230,")
r("dist=Math.hypot(dx,dz)||.01,w=z.win;","dist=Math.hypot(dx,dz)||.01,w=z.win,lvl=Math.abs(P.fy-z.pos.y)<1.35*Math.max(1,z.scale);")
r("if(dist<2.6&&!z.big){z.atk+=dt;","if(dist<2.6&&!z.big&&lvl){z.atk+=dt;")
r("z.pos.set(z.from.x+(tx-z.from.x)*k,0,z.from.z+(tz-z.from.z)*k);g.position.y=Math.sin(k*Math.PI)*1.15;","z.pos.set(z.from.x+(tx-z.from.x)*k,z.from.y+(groundAt(tx,tz)-z.from.y)*sst(.1,.75,k),z.from.z+(tz-z.from.z)*k);g.position.y=z.pos.y+Math.sin(k*Math.PI)*1.15;")
r("z.direct=dist<16&&clearLine(z.pos.x,z.pos.z,px,pz);","z.direct=dist<16&&clearLine(z.pos.x,z.pos.z,px,pz);if(mapId){const v=chest(z),q=P.pos.clone().sub(v),d=q.length();z.sees=dist<18&&wallDist(v,q.divideScalar(d),d)>=d-.4}else z.sees=z.direct;")
r("if(!z.direct||z.lu||dist>15||dist<1.7)return null;","if(!z.sees||z.lu||dist>15||dist<1.7)return null;")
r("if(dist<R)hitPlayer(z.type==='boss'?60:70,z)}else if(dist<reach+.65)hitPlayer(","if(dist<R&&lvl)hitPlayer(z.type==='boss'?60:70,z)}else if(dist<reach+.65&&lvl)hitPlayer(")
r("else if(dist<reach&&!S.down&&!z.lu&&z.type==='bloat')","else if(dist<reach&&lvl&&!S.down&&!z.lu&&z.type==='bloat')")
r("else if(dist<reach&&!S.down&&!z.lu){z.atk=","else if(dist<reach&&lvl&&!S.down&&!z.lu){z.atk=")
r("if(n>=0&&n<b&&(!a||!c||kind[I(cx+a,cz)]===FLOOR&&kind[I(cx,cz+c)]===FLOOR)){","const u=I(cx,cz),q=I(cx+a,cz+c),e=I(cx+a,cz),f=I(cx,cz+c);if(n>=0&&n<b&&(!a||!c?walk(u,q):walk(u,e)&&walk(u,f)&&walk(e,q)&&walk(f,q))){")
r("    if(dist<z.near){z.pos.x-=","    if(dist<z.near&&Math.abs(z.pos.y-P.fy)<1.6){z.pos.x-=")
r("if(!(z.win.yard&&yardOpen()&&rise(z)))z.pos.set(z.win.pos.x+z.win.dx*7,0,z.win.pos.z+z.win.dz*7)}","if(!(digs(z.win)&&rise(z)))z.pos.set(z.win.pos.x+z.win.dx*7,0,z.win.pos.z+z.win.dz*7)}")
r("g.position.x=z.pos.x;g.position.z=z.pos.z;if(z.state!=='climb')g.position.y=z.lift;","if(z.state!=='climb'){const h=groundAt(z.pos.x,z.pos.z);if(z.state==='chase'&&z.pos.y-h>.45){z.vy-=22*dt;z.pos.y=Math.max(h,z.pos.y+z.vy*dt)}else{z.vy=0;z.pos.y=z.state==='chase'?z.pos.y+(h-z.pos.y)*Math.min(1,dt*15):h}}\n  g.position.x=z.pos.x;g.position.z=z.pos.z;if(z.state!=='climb')g.position.y=z.pos.y+z.lift;")
r("rise:0,kvx:0,","rise:0,vy:0,kvx:0,")
# player
r("const P={pos:V(33,1.65,44),","const EYE=1.65,P={fy:0,vy:0,pos:V(33,EYE,44),")
r("P.pos.set(M().start[0],1.65,M().start[1]);","P.fy=groundAt(...M().start);P.vy=0;P.pos.set(M().start[0],EYE+P.fy,M().start[1]);")
r("const k=Math.min(1,dt*12);P.vx+=","const onIce=icy[I(at(P.pos.x),at(P.pos.z))]&&P.vy===0,k=Math.min(1,dt*(onIce?2.1:12));if(onIce&&P.vx**2+P.vz**2>9)tip1('ice','Ice is slippery. Slow down or turn early');P.vx+=")
r("  pushOut(P.pos,.5);P.bob=","""  pushOut(P.pos,.5,P.fy);
  {const h=groundAt(P.pos.x,P.pos.z);if(P.fy-h>.45||P.vy<0){P.vy-=22*dt;P.fy+=P.vy*dt;if(P.fy<=h){if(P.vy<-5){hiss(300,90,.16,.3,.8,0,'lowpass');S.shake=Math.max(S.shake,.12)}P.fy=h;P.vy=0}}else P.fy+=(h-P.fy)*Math.min(1,dt*16);P.pos.y=EYE+P.fy}
  P.bob=""")
r("P.pos.y=Math.max(.35,1.65-S.downT*1.6);","P.pos.y=P.fy+Math.max(.35,EYE-S.downT*1.6);")
r("if(solidAt(nx+v.x*.7,nz+v.z*.7))go=false;else{p.x=nx;p.z=nz}}","if(solidAt(nx+v.x*.7,nz+v.z*.7,p.y))go=false;else{p.x=nx;p.z=nz;p.y=groundAt(nx,nz)}}")
r("g.position.set(P.pos.x+v.x*1.2,0,P.pos.z+v.z*1.2)","g.position.set(P.pos.x+v.x*1.2,P.fy,P.pos.z+v.z*1.2)")
r("puff(V(p.x+Math.sin(a)*R,h,p.z+Math.cos(a)*R),pick([0x9fe8ff","puff(V(p.x+Math.sin(a)*R,p.y+h,p.z+Math.cos(a)*R),pick([0x9fe8ff")
r("smoke(V(p.x,.3,p.z),1,0x4a4442","smoke(V(p.x,p.y+.3,p.z),1,0x4a4442")
r("g.position.set(x,0,z);\n    fxAdd(g,fall","const gy=groundAt(x,z);g.position.set(x,gy,z);\n    fxAdd(g,fall")
r("const c=V(x,.5,z);blast(c,4.7","const c=V(x,gy+.5,z);blast(c,4.7")
r("while(D>1&&solidAt(x0+fx*D,z0+fz*D))D-=.3;","while(D>1&&solidAt(x0+fx*D,z0+fz*D,P.fy))D-=.3;")
r("g.position.set(x0+fx*D,0,z0+fz*D);","const gy=groundAt(x0+fx*D,z0+fz*D);g.position.set(x0+fx*D,gy,z0+fz*D);")
r("puff(V(me.x+rnd(-.5,.5),rnd(1.5),","puff(V(me.x+rnd(-.5,.5),gy+rnd(1.5),")
r("blast(V(me.x,1,me.z),3.6","blast(V(me.x,gy+1,me.z),3.6")
r("if(z.state==='chase'&&!solidAt(x,y)){","if(z.state==='chase'&&!solidAt(x,y,z.pos.y)){")
r("&&!solidAt(P.pos.x+mx*(t+.6),P.pos.z+mz*(t+.6)))t+=.25;","&&!solidAt(P.pos.x+mx*(t+.6),P.pos.z+mz*(t+.6),groundAt(P.pos.x+mx*t,P.pos.z+mz*t)))t+=.25;")
r("  P.pos.x+=mx*t;P.pos.z+=mz*t;S.blink=","  P.pos.x+=mx*t;P.pos.z+=mz*t;P.fy=Math.max(P.fy,groundAt(P.pos.x,P.pos.z));P.pos.y=EYE+P.fy;S.blink=")
r("g.position.set(p.x,1.05,p.z);scene.add(g);drops.push({id,g,m,t:24});","const y=groundAt(p.x,p.z)+1.05;g.position.set(p.x,y,p.z);scene.add(g);drops.push({id,g,m,y,t:24});")
r("d.g.position.y=1.05+Math.sin","d.g.position.y=d.y+Math.sin")
r("d.g.position.z-P.pos.z)<1.3;","d.g.position.z-P.pos.z)<1.3&&Math.abs(d.y-1-P.fy)<1.9;")
r("if(d>(u.reach||2.3)||!usable(u))continue;","if(d>(u.reach||2.3)||Math.abs(u.pos.y-1.3-P.fy)>1.5||!usable(u))continue;")
r("if(s.p.y+d.y*end<.15){","if(s.p.y+d.y*end<groundAt(s.p.x,s.p.z)+.17){")
r("setY(clamp(s.p.y,1.2,2))","setY(clamp(s.p.y,groundAt(s.p.x,s.p.z)+1.2,groundAt(s.p.x,s.p.z)+2))")
r("u.bob.position.y=1.7+Math.sin","u.bob.position.y=u.by+1.7+Math.sin")
r("altarGem.position.y=2.1+","altarGem.position.y=altar.pos.y+.9+")
r("puff(V(caul.pos.x+rnd(-.5,.5),1.3,","puff(V(caul.pos.x+rnd(-.5,.5),caul.pos.y+.1,")
i=s.index("  let[x,z]=m.caul.map(mid);caul.pos.set");j=s.index("  skulls.forEach((k,j)=>{const q=m.skulls[j];k.m.position")
s=s[:i]+"""  let[x,z]=m.caul.map(mid),y=fh[I(...m.caul)];caul.pos.set(x,y+1.2,z);caul.glow.position.set(x,y+1.7,z);caul.beam.position.set(x,y+4.2,z);caul.book.position.set(x,y+2.2,z);caul.brew.position.set(x,y+1.2,z);
  [x,z]=m.altar.map(mid);y=fh[I(...m.altar)];altar.pos.set(x,y+1.2,z);altar.glow.position.set(x,y+2.1,z);altar.sig.position.set(x,y+.03,z);altarGem.position.set(x,y+2.1,z);[x,z]=m.forge.map(mid);y=fh[I(...m.forge)];forge.pos.set(x,y+1.2,z);forge.sig.position.set(x,y+.03,z);
"""+s[j:]
# saves made in the old Winterhold keep everything but the doors
r("run:{s:{round:S.round,","run:{v:2,s:{round:S.round,")
r("const boot=d=>{const run=[d?.run,store.get('run',null)].find(goodRun);if(!run)return;","const boot=d=>{const run=[d?.run,store.get('run',null)].find(goodRun);if(!run)return;if(run.map&&run.v!==2){run.doors=[];run.lit=[];run.s.skulls=0}")
r("window.gravewick={","window.gravewick={groundAt,cellH,fh,icy,walk,clearLine,blocksShot,pushOut,tall,")
