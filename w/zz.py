# ---- THE CINDERWORKS: a third map. A dead bell foundry whose furnace, molten channels and drop hammer are yours to use ----
# 1. the code used to ask "is this Winterhold" by asking whether the map was not the first one
s=re.sub(r"(?<!==)(?<![\w!.])mapId\?",'wint()?',s)
s=re.sub(r"(?<!==)(?<![\w!.])mapId&&",'wint()&&',s)
s=s.replace('if(mapId)','if(wint())')
r("let mapId=0,pitOn=false;","let mapId=0,pitOn=false;const wint=()=>mapId===1,works=()=>mapId===2&&!pitOn;")
r("const OX=48,GW=82,","const OX=48,OW=84,GW=118,")
r("mapAt=x=>x>=OX?1:0;","mapAt=x=>x>=OW?2:x>=OX?1:0;")
r("bestKey=()=>(wint()?'best1':'best')","bestKey=()=>['best','best1','best2'][mapId]")
r("function stepStorm(dt){if(!mapId)return;","function stepStorm(dt){if(!wint())return;")
r("function stepToll(dt){if(wint())return;","function stepToll(dt){if(mapId)return;")
r("stepUnder(dt,t);if(wint())return stepKing(dt);","stepUnder(dt,t);if(mapId===2)return;if(wint())return stepKing(dt);")
r("S.event==='graves'?true:wint()?Math.random()<DIG","S.event==='graves'?true:mapId?Math.random()<DIG*(mapId===2?.6:1)")
r("if(type==='boss'&&!mapId){z.gone=0;","if(type==='boss'&&!wint()){z.gone=0;")
r("function stepUnder(dt,t){if(!mapId||","function stepUnder(dt,t){if(!wint()||")
r("if(!mapId&&r>=5&&n>.3","if(!wint()&&r>=5&&n>.3");r("if(!mapId&&r>=7&&n>.5","if(!wint()&&r>=7&&n>.5")
r("if(!mapId&&Math.random()<dt*14)","if(!wint()&&Math.random()<dt*14)")
r("const k=wint()?0:clamp((-c.y-.4)/2.6,0,1)","const k=mapId?0:clamp((-c.y-.4)/2.6,0,1)")
r("if(x>=OX||kind[i]!==WALL||tall[i]<4)continue;","if(mapAt(x)!==mapId||kind[i]!==WALL||tall[i]<4)continue;")
r("W=mapId;if(p){p.g","W=wint()?1:0;if(p){p.g")
r("const G=wint()?wGeo:zGeo,k=mapId*2;","const G=wint()?wGeo:zGeo,k=wint()?2:0;")
r("(d.x>=OX+0&&d.m===1?1:0)===mapId","d.m===mapId")
r("x0=wint()?OX+1:1,x1=wint()?OX+33:48,","x0=[1,OX+1,OW+1][mapId],x1=[48,OX+33,OW+33][mapId],")
r("...(wint()?[]:[[rope,'Bell']])","...(mapId?[]:[[rope,'Bell']]),...(works()?[[FURN,'Furnace'],[HAM,'Hammer']]:[])")
r("[caul,'Cauldron']","[caul,['Cauldron','Well','Crucible'][mapId]]")
s=s.replace("(run.map||0)!==mapId","runMap(run)!==mapId").replace("setMap(run.map?1:0)","setMap(runMap(run))")
r("function start(run){","const runMap=q=>clamp(q&&q.map|0,0,MAPS.length-1);\nfunction start(run){")
r("setMap(store.get('map',0)?1:0)","setMap(runMap({map:store.get('map',0)}))")
r("for(const i of[0,1])$('map'+i).onclick=()=>{if(pitOn||mapId!==i){leavePit();setMap(i)}};","for(const[i,b]of[[0,'map0'],[1,'map1'],[2,'map3']])$(b).onclick=()=>{if(pitOn||mapId!==i){leavePit();setMap(i)}};")
r("""<button id="map2" class="quiet" aria-pressed="false">The Arena</button>""","""<button id="map3" class="quiet" aria-pressed="false">The Cinderworks</button><button id="map2" class="quiet" aria-pressed="false">The Arena</button>""")
r("$('map1').setAttribute('aria-pressed',!!i&&!pitOn);","$('map1').setAttribute('aria-pressed',i===1&&!pitOn);$('map3').setAttribute('aria-pressed',i===2&&!pitOn);")
r("uIce.value=i;scene.environment","uIce.value=i===1?1:0;uSoot.value=i===2&&!pitOn?1:0;scene.environment")
r("hemi.intensity=i?.6:.3;torchL","hemi.intensity=i===1?.6:.3;torchL")
r("{const a=i?RUNEC:0xff3fae;","{const a=[0xff3fae,RUNEC,0xffb020][i];")
r("forge.sig.material.color.setHex(i?0x4fb8ff:0xff8a2a)","forge.sig.material.color.setHex(i===1?0x4fb8ff:0xff8a2a)")
r("k.s.material.color.setHex(i?0x6f8fb0:0x8a3c38)","k.s.material.color.setHex([0x8a3c38,0x6f8fb0,0x5a5c42][i])")
r("const p=altar.pos.clone(),c=wint()?RUNEC:0xff5fc4;","const p=altar.pos.clone(),c=[0xff5fc4,RUNEC,0xffb020][mapId];")
r("const RUNEC=0x4dffc8,POOL=()=>wint()?0x58c4ff:0xb8ff8a;","const RUNEC=0x4dffc8,POOL=()=>[0xb8ff8a,0x58c4ff,0xffa030][mapId];")
r("${wint()?'drop a coin in the well':'stir the cauldron'}","${['stir the cauldron','drop a coin in the well','skim the crucible'][mapId]}")
r("${u.d.m?'shatter the ice':'open the way'}","${['open the way','shatter the ice','raise the shutter'][u.d.m]}")
# the sky over the works: sulphur smoke, lit from below
r("uIce={value:0},","uIce={value:0},uSoot={value:0},")
r("m:{value:MOON},ice:uIce,","m:{value:MOON},ice:uIce,soot:uSoot,")
r("varying vec3 p;uniform float uT,ice,red,wx,dk,dawn;","varying vec3 p;uniform float uT,ice,red,wx,dk,dawn,soot;")
r("if(ice>.5&&h>.05){","if(soot>.5){float sm=F(vec2(a*2.3+uT*.01,h*4.2-uT*.022)),l=dot(c,vec3(.6,.3,.1));c=l*vec3(1.05,1.02,.66)*1.15+mix(vec3(.052,.054,.03),vec3(.012,.013,.009),smoothstep(.0,.6,h))*(.45+1.1*sm);c+=vec3(.9,.3,.05)*exp(-max(h,0.)*9.)*(.18+.4*sm)*.55*smoothstep(-.01,.03,h);}\nif(ice>.5&&h>.05){")
r("for(const cold of[0,1]){const w=128,h=64,","for(const cold of[0,1,2]){const w=128,h=64,")
r("a[i+3]=1;if(cold){","a[i+3]=1;if(cold===2){const l=a[i]*.5+a[i+1]*.35+a[i+2]*.15,e=sst(.35,-.1,Math.abs(d.y))*.07;a[i]=l*1.02+e;a[i+1]=l*.98+e*.42;a[i+2]=l*.66+e*.1}else if(cold){")
# 2. the floor plan
r("  {name:'The Crypt',x:38,z:24,w:9,h:11,b:-6,tint:0x9fb8b4,dig:1},\n","""  {name:'The Crypt',x:38,z:24,w:9,h:11,b:-6,tint:0x9fb8b4,dig:1},
  // the Cinderworks: nothing lines up, and everything bends round the furnace
  {name:'The Casting Floor',x:OW+2,z:20,w:16,h:15,dig:1,floor:'sand'},
  {name:'The Furnace Hall',x:OW+13,z:3,w:13,h:16,floor:'iron'},
  {name:'The Hammer Shop',x:OW+19,z:20,w:13,h:8,floor:'iron'},
  {name:'The Cooling Yard',x:OW+19,z:29,w:13,h:6,dig:1,floor:'sand'},
  {name:'The Pattern Loft',x:OW+2,z:12,w:10,h:7,b:2.4,floor:'wood'},
  {name:'The Charging Deck',x:OW+2,z:2,w:10,h:9,b:3.6,floor:'iron'},
  {name:'The Mould Gallery',x:OW+27,z:3,w:5,h:16,floor:'sand'},
""")
r("const FROST=7,","const FROST=7,CAST=19,FURNH=20,HAMR=21,COOL=22,LOFT=23,DECK=24,GALL=25,")
r("[OX+31,1.62,25,-.2,-.15]]},\n];","""[OX+31,1.62,25,-.2,-.15]]},
  {name:'The Cinderworks',go:'Enter the Cinderworks',room:CAST,start:[OW*2+30,65.6],cam:[OW*2+31.4,1.75,66],caul:[OW+30,21],altar:[OW+4,5],forge:[OW+30,10],boss:'The Bellfounder',wake:'Hit him while he prays, or lure him over running metal',fallen:'The Cinderworks have fallen',held:'You held the Cinderworks',open:'Hold the works',
    fog:0x2b2c1b,dens:.0145,moon:0xd6d2a0,sky:0x6d6f52,ground:0x33241a,torch:0xf4d08a,eye:0xff7a1e,halo:0xff9a2a,skulls:[[OW+9,5.32,28,1,1],[OW+19,4.5,14,0,-.4],[OW+26,1.5,33,.2,.1],[OW+10,5.35,3,0,0],[OW+31,1.42,16,.1,0]]},
];""")
r("[43,22,2,1,-6]]))for(let a=x;","[43,22,2,1,-6]]))for(let a=x;")
r("[33,29,5,2,-1,0,-6]]))","[33,29,5,2,-1,0,-6]],by([[5,20,2,2,0,-1,0],[13,14,2,2,-1,0,0],[13,7,3,2,-1,0,0],[8,12,2,1,0,-1,2.4]],OW)))")
r("const hill=(x,z,m=mapId)=>{if(!m||x<84)return 0;","const hill=(x,z,m=mapId)=>{if(m===2){const X=x-OW*2;if(X>29||z>46)return 0;const a=clamp((29-X)/8,0,1),h=z<22?3.6:z<26?3.6-(z-22)*.3:z<36?2.4:2.4*(1-(z-36)/10);return h*a*a*(3-2*a)}if(!m||x<84)return 0;")
r("for(let z=6;z<11;z++)tall[I(OX+32,z)]=4.6;","for(let z=2;z<20;z++)for(let x=12;x<27;x++){const i=I(OW+x,z);if(kind[i]===WALL)tall[i]=Math.max(tall[i],8.2)}for(let z=28;z<36;z++)for(let x=18;x<33;x++){const i=I(OW+x,z);if(kind[i]===WALL&&z>28&&x>18)tall[i]=3.7} // the hall is tall and the yard wall is low\nfor(let z=6;z<11;z++)tall[I(OX+32,z)]=4.6;")
r("[32,29,0,1,1250,YARD,CRYPT]]\n","[32,29,0,1,1250,YARD,CRYPT],...by([[14,19,1,0,750,0,1],[18,22,0,1,750,0,2],[18,31,0,1,1000,0,3],[5,19,1,0,1000,0,4],[24,19,1,0,1000,1,2],[27,28,1,0,1000,2,3],[12,14,0,1,1000,4,1],[8,11,1,0,1250,4,5],[12,7,0,1,1250,5,1],[26,8,0,1,1000,1,6],[29,19,1,0,1250,2,6]],OW).map(d=>[...d.slice(0,5),d[5]+CAST,d[6]+CAST])]\n")
r("[45,13,1,0,STAIR]]\n","[45,13,1,0,STAIR],...by([[1,24,-1,0,0],[1,31,-1,0,0],[5,35,0,1,0],[14,35,0,1,0],[16,2,0,-1,1],[22,2,0,-1,1],[32,22,1,0,2],[32,25,1,0,2],[32,31,1,0,3],[25,35,0,1,3],[29,35,0,1,3],[1,15,-1,0,4],[1,5,-1,0,5],[6,1,0,-1,5],[32,6,1,0,6],[32,14,1,0,6],[29,2,0,-1,6]],OW).map(w=>[...w.slice(0,4),w[4]+CAST])]\n")
r("// given the feet's height, a floor that is too high","""for(const[t,h,l]of[['iron',6,[[6,24],[13,23],[4,32],[24,21],[22,26],[29,25]]],['flask',1.3,[[3,28],[16,33],[2,34],[14,5],[25,4],[31,5],[28,16],[20,30]]],['mbell',1.5,[[14,28],[15,29],[22,32],[26,33],[31,34],[29,31],[31,16],[28,11]]],['bench',1,[[4,16],[5,16],[9,15],[31,12],[31,13]]],['coal',1.3,[[10,3],[11,3],[11,4],[13,18],[31,27]]],['crucible',1.4,[[30,21]]],['smelt',1.2,[[4,5]]],['anvil',1.3,[[30,10]]],['leg',7,[[23,23],[23,24],[26,23],[26,24]]]])for(const[x,z]of by(l,OW))prop(t,x,z,h);
for(const[x0,x1,z0,z1,h,t]of[[8,12,27,31,4.6,'greatbell'],[17,22,8,14,11,'furnace']])for(let z=z0;z<z1;z++)for(let x=x0;x<x1;x++){const i=I(OW+x,z);kind[i]=PROP;tall[i]=h;if(x===x0&&z===z0)props.push({t,x:OW+x,z,h,r:0,b:0})}
// given the feet's height, a floor that is too high""")
# another map's walls are not here, even though they share the grid
r("if(cx<0||cz<0||cx>=GW||cz>=GH)return true;const i=I(cx,cz);return kind[i]!==FLOOR","if(cx<0||cz<0||cx>=GW||cz>=GH||begun&&mapAt(cx)!==mapId)return true;const i=I(cx,cz);return kind[i]!==FLOOR")
r("if(cx<0||cz<0||cx>=GW||cz>=GH)return y<.02||Math.abs(x)>220||","if(cx<0||cz<0||cx>=GW||cz>=GH||begun&&mapAt(cx)!==mapId)return y<.02||Math.abs(x)>320||")
# 3. materials: sooty brick, iron plate, black casting sand
r("const plankT=surf(","""const brickT=surf(n1/2,n1/150,(u,v,o)=>{const R=16,C=6,y=v*R,q=Math.floor(y),fy=y-q,x=u*C+(q%2)*.5,p=Math.floor(x),fx=x-p,id=NV[(q*53+(p%C)*17+7)&65535],id2=NV[(q*31+(p%C)*71+3)&65535],e=Math.min(Math.min(fx,1-fx)*R/C*.5,Math.min(fy,1-fy)),f=fbm(u*32,v*32,32,4),b=fbm(u*4+3,v*4,4,3),m=sst(.05,.15,e+(f-.5)*.09),burnt=id>.8?.45:1,c=(.2+.16*id2+(f-.5)*.2)*burnt,s=.55+b*.8;o.h=m*(.6+.2*id)+f*.2;o.r=(m*c*1.18+(1-m)*.085)*s;o.g=(m*c*.82+(1-m)*.08)*s;o.b=(m*c*.62+(1-m)*.07)*s;o.q=.93-m*.2*id-(burnt<1?.25*m:0)});
const plateT=surf(n1/2,n1/300,(u,v,o)=>{const x=u*2,y=v*2,px=x-Math.floor(x),py=y-Math.floor(y),e=Math.min(px,1-px,py,1-py),f=fbm(u*32,v*32,32,4),b=fbm(u*5,v*5+2,5,3),seam=sst(.004,.014,e),rx=Math.min(Math.abs(((px*8)%1+1)%1-.5),1),near=e<.07&&e>.025?1:0,rv=near*sst(.3,.12,Math.hypot(((Math.min(py,1-py)<.07?px:py)*8%1)-.5,(e-.047)/.022*.3)),dx=((u+v)*16%1+1)%1-.5,dy=((u-v)*16%1+1)%1-.5,tr=e>.09?sst(.2,.08,Math.abs(dx)*.6+Math.abs(dy)*2.2)*(((Math.floor((u+v)*16)+Math.floor((u-v)*16))%2+2)%2):0,rust=sst(.46,.64,b*.7+f*.35);o.h=seam*.5+rv*.35+tr*.3+f*.08;const c=(.13+.05*f+.05*tr+.06*rv)*(seam*.8+.2);o.r=c*(1+rust*.75);o.g=c*(.98+rust*.05);o.b=c*(.94-rust*.35);o.q=.5+rust*.42-tr*.12});
const sandT=surf(n1/2,n1/170,(u,v,o)=>{const f=fbm(u*48,v*48,48,4),b=fbm(u*5,v*5,5,4),g=NV[((u*n1|0)*37+(v*n1|0)*91)&65535],cl=sst(.62,.72,fbm(u*18+4,v*18,18,3)),c=.075+.075*b+(f-.5)*.09+(g>.975?.12:0);o.h=f*.45+b*.6+cl*.35;o.r=c*1.16+cl*.03;o.g=c*1.0+cl*.022;o.b=c*.8+cl*.014;o.q=.96-b*.12});
const plankT=surf(""")
r("pud=smoothstep(.44,.6,na+(.5-texture2D(roughnessMap,vUv).r)*.35);","pud=smoothstep(.44,.6,na+(.5-texture2D(roughnessMap,vUv).r)*.35);\n#ifdef DRY\npud*=smoothstep(.56,.68,na)*.8;\n#endif\n")
r("diffuseColor.rgb=mix(diffuseColor.rgb,vec3(.03,.042,.014)","#ifdef SOOT\ndiffuseColor.rgb*=mix(1.,.3,smoothstep(.45,.72,nb*.5+na*.55));\n#else\ndiffuseColor.rgb=mix(diffuseColor.rgb,vec3(.03,.042,.014)")
r("(1.-smoothstep(.6,3.6,vWq.y))*.85);\n#endif","(1.-smoothstep(.6,3.6,vWq.y))*.85);\n#endif\n#endif")
r("const snowM=stuff(","const brickM=worldM(brickT);brickM.defines.SOOT=1;const plateM=worldM(plateT,1),sandM=worldM(sandT,1),loftM=worldM(plankT,1);for(const m of[plateM,sandM,loftM])m.defines.DRY=1;\nconst snowM=stuff(")

# 4. the building
r("function winterhold(){",r"""const LAMPS=[],WMOUTH=[];
function cinderworks(){const X0=OW*2,K=(x,z)=>x>=OW&&z>=0&&x<GW&&z<GH?kind[I(x,z)]:VOID,open=k=>k===FLOOR||k===PROP||k===DOOR||k===WIN,isSt=i=>gx[i]||gz[i],D4=[[1,0],[-1,0],[0,1],[0,-1]];
  const W=[],St=[],nose=[],cop=[],pier=[],plinth=[],rail=[],pipe=[],ring_=[],F={sand:[],iron:[],wood:[]},side=[],lip=[],tr=[],sheet=[],rub=[],hookG=[];
  const brk=(k=1)=>C.setRGB(rnd(.86,1.12)*k,rnd(.86,1)*k,rnd(.8,1)*k).clone();
  for(let z=0;z<GH;z++)for(let x=OW;x<GW;x++){const k=K(x,z),i=I(x,z),X=mid(x),Z=mid(z);if(!k)continue;const y=fh[i];
    if(k===WALL){const H=tall[i];W.push([X,H/2-.25,Z,0,0,0,1,(H+.5)/5,1,brk()]);cop.push([X,H+.06,Z,0,0,0,2.14,.2,2.14]);if(H>4&&(x*7+z*3)%5===0)cop.push([X+rnd(-.4,.4),H+.24,Z,0,rnd(-.2,.2),0,rnd(.7,1.5),.22,rnd(1,1.7)]);
      for(const[a,b]of D4){const j=I(x+a,z+b),kk=K(x+a,z+b);if(kk!==FLOOR&&kk!==PROP)continue;const yy=isSt(j)?fh[j]-.6:fh[j],px=X+a*1.02,pz=Z+b*1.02,ry=a?Math.PI/2:0,tx=b?1:0,tz=a?1:0,h=H-yy;
        plinth.push([px,yy+.16,pz,0,ry,0,2.04,.34,.2]);if((a?z:x)%4===1)pier.push([X+a*1.06,yy+h/2,Z+b*1.06,0,ry,0,.72,h,.34]);
        if(h>4.4){rail.push([px+a*.04,yy+4.02,pz+b*.04,0,ry,0,2.04,.16,.12]);if(roomOf[j]!==GALL&&(a+b)>0&&K(x-(a?0:1),z-(b?0:1))===WALL)pipe.push([X+a*1.22,yy+4.42,Z+b*1.22,a?Math.PI/2:0,0,a?0:Math.PI/2,1,2.04,1]);if((x+z)%3===0)ring_.push([X+a*1.16,yy+4.42,Z+b*1.16,0,ry,0,.1,.44,.34])}
        if(Math.random()<.5)for(let n=0;n<3;n++){const q=rnd(.05,.16);rub.push([X+a*rnd(1.2,1.6)+tx*rnd(-1,1),yy+q*.4,Z+b*rnd(1.2,1.6)+tz*rnd(-1,1),rnd(3),rnd(3),rnd(3),q,q*.7,q])}}
      continue}
    if(k===WIN){W.push([X,(y+.5)/2-.25,Z,0,0,0,1,(y+1.4)/5,1,brk()],[X,(y+3.3+tall[i])/2,Z,0,0,0,1,Math.max(.04,(tall[i]-y-3.3)/5),1,brk()]);cop.push([X,tall[i]+.06,Z,0,0,0,2.14,.2,2.14]);plinth.push([X,y+.98,Z,0,0,0,2.02,.16,2.02],[X,y+3.32,Z,0,0,0,2.02,.2,2.06]);continue}
    if(!open(k))continue;
    if(isSt(i)){const dx=Math.sign(gx[i]),dz=Math.sign(gz[i]),lo=y-.6;for(let n=0;n<5;n++){const H=lo+(n+1)*.24,o=-.8+n*.4;St.push([X+dx*o,H/2-.012,Z+dz*o,0,0,0,dx?.4:2,H,dz?.4:2]);nose.push([X+dx*(o-.17),H-.02,Z+dz*(o-.17),0,dx?Math.PI/2:0,0,2,.06,.1])}continue}
    const fl=ROOMS[roomOf[i]]?.floor||'iron';F[k===DOOR?'iron':fl].push([X,y,Z,0,0,0,1,1,1,C.setScalar(fl==='sand'?rnd(1.05,1.25):fl==='wood'?rnd(1,1.2):rnd(.72,.9)).clone()]);
    if(y>0)for(const[a,b]of D4){const j=I(x+a,z+b);if(!open(K(x+a,z+b)))continue;const h2=isSt(j)?(gx[j]*a+gz[j]*b!==0?y:fh[j]-.6):fh[j];if(y-h2<.3)continue;side.push([X+a*.5,y/2-.012,Z+b*.5,0,0,0,a?.5:1,y/5,b?.5:1,brk()]);lip.push([X+a*.95,y+.05,Z+b*.95,0,a?Math.PI/2:0,0,2.02,.14,.16])}}
  const cube=new T.BoxGeometry(2,5,2),u1=new T.BoxGeometry(1,1,1),fg=new T.PlaneGeometry(2,2).rotateX(-Math.PI/2),paint=c=>bake([[u1,c]]);
  inst(cube,brickM,W);if(side.length)inst(cube,brickM,side);inst(u1,brickM,St);inst(u1,brickM,pier);inst(paint('#4d463c'),mat,cop,false);inst(paint('#5b4f42'),mat,plinth,false);inst(paint('#3b3631'),ironM,nose,false);if(lip.length)inst(paint("#3b3631"),ironM,lip,false);inst(paint('#3a2e27'),ironM,rail,false);
  inst(bake([[new T.CylinderGeometry(.16,.16,1,10),'#6b4a36']]),ironM,pipe,false);inst(paint('#2c2826'),ironM,ring_,false);inst(fg,sandM,F.sand,false);inst(fg,plateM,F.iron,false);inst(fg,loftM,F.wood,false);inst(bake([[new T.DodecahedronGeometry(1,0),'#4a4038']]),mat,rub,false);
  // iron trusses over the rooms, with half the roof fallen in
  const truss=(x,z0,z1,y)=>{const L=z1-z0,c=(z0+z1)/2,n=Math.max(2,Math.round(L/3.2));tr.push([x,y,c,0,0,0,.22,.26,L],[x,y+1.5,c,0,0,0,.16,.18,L]);for(let q=0;q<n;q++){const a=z0+L*(q+.5)/n,l=L/n,d=Math.hypot(l,1.5),r=Math.atan2(1.5,l);tr.push([x,y+.75,a,q%2?r:-r,0,0,.1,.1,d])}},
    trussX=(z,x0,x1,y)=>{const L=x1-x0,c=(x0+x1)/2,n=Math.max(2,Math.round(L/3.2));tr.push([c,y,z,0,0,0,L,.26,.22],[c,y+1.5,z,0,0,0,L,.18,.16]);for(let q=0;q<n;q++){const a=x0+L*(q+.5)/n,l=L/n,d=Math.hypot(l,1.5),r=Math.atan2(1.5,l);tr.push([a,y+.75,z,0,0,q%2?r:-r,d,.1,.1])}};
  for(const x of[28,33.6])truss(X0+x,5,16.4,8.3),truss(X0+x,27.6,39,8.3);for(const x of[45.4,50])truss(X0+x,5,39,8.3);for(const z of[41,47,53.4])if(z<55)trussX(X0*0+z,X0+37,X0+65,5.1);for(const z of[9,15,21,28,34])trussX(z,X0+53,X0+65,5.1);for(const z of[27.5,34])trussX(z,X0+3,X0+25,7.6);
  inst(paint('#3d3029'),ironM,tr);
  const roof=(x0,x1,z0,z1,y,keep)=>{for(let x=x0;x<x1;x+=2)for(let z=z0;z<z1;z+=4)if(fbm(x*.17,z*.13,256,2)>keep)sheet.push([X0+x+1,y+rnd(-.05,.05),z+2,rnd(-.03,.03),0,rnd(-.03,.03),2.02,.06,4.05])};roof(26,34,6,38,9.95,.47);roof(44,52,6,38,9.95,.47);roof(38,64,40,56,6.75,.45);roof(54,64,6,38,6.75,.42);roof(4,24,24,38,9.25,.45);
  inst(paint('#574236'),mat,sheet);
  // chains and hooks over the floors
  for(const[x,z,y,l]of[[31,45.5,9,4.4],[9,47,9,3.6],[30.4,33,8.2,3.2],[47.6,35,8.2,2.6],[56,43,5,1.7],[60.6,51,5,1.5],[59,25,5,1.6],[14,30,7.5,2.6],[45,64,8,3.4]]){for(let n=0;n<l/.17;n++)hookG.push([X0+x,y-n*.17,z,Math.PI/2*0,n%2?Math.PI/2:0,0,1,1.35,1]);}
  inst(bake([[new T.TorusGeometry(.07,.02,5,10),'#57504c']]),ironM,hookG,false);
  const o=[],b=(c,x,y,z,sx,sy,sz,rx=0,ry=0,rz=0)=>o.push([box,c,X0+x,y,z,rx,ry,rz,sx,sy,sz]);
  for(const[x,z,y]of[[31,45.5,4.6],[9,47,5.4],[30.4,33,5],[59,25,3.4],[14,30,4.9]])o.push([new T.TorusGeometry(.2,.055,7,14,4.4),'#4b4440',X0+x,y-.14,z,0,0,-.8],[cyl(.07,.1,.24,8),'#4b4440',X0+x,y+.13,z]);
  // a crane runs over the casting floor, with a ladle still hanging from it
  for(const x of[5,35])b('#33291f',x,8.6,55,.3,.5,28);b('#43352a',20,9,46,30.6,.55,.6);b('#43352a',20,9,47.4,30.6,.55,.6);b('#2f2825',24,9.6,46.7,2.4,.9,2.2);for(const x of[5,35])for(const z of[42,55,68])b('#33291f',x,4.3,z,.3,8.6,.3);
  o.push([new T.LatheGeometry([[0,0],[.8,.05],[1,.5],[1.05,1.5],[1.18,1.56],[1.18,1.66],[.98,1.62],[.9,.5],[0,.25]].map(q=>new T.Vector2(...q)),20),'#3b332f',X0+24,5.6,46.7],[new T.TorusGeometry(1.25,.06,6,20,Math.PI),'#4b4440',X0+24,6.9,46.7],[cyl(.05,.05,1.1,6),'#4b4440',X0+24,8.7,46.7]);
  // window and door iron
  for(const q of wins)if(q.m===2){const x=mid(q.x),z=mid(q.z),r=q.dx?Math.PI/2:0;for(const a of[-1,1])o.push([box,'#352b25',x+(r?0:a*.98),q.b0+2.15,z+(r?a*.98:0),0,r,0,.16,2.3,2.1]);o.push([box,'#352b25',x,q.b0+3.2,z,0,r,0,2,.14,2.12])}
  for(const d of doors)if(d.m===2){const x=d.pos.x,z=d.pos.z,r=d.az?Math.PI/2:0,t=tall[I(d.x-d.ax,d.z-d.az)];for(const a of[-1,1])o.push([box,'#3a3029',x+(r?0:a*1.92),d.b0+2.2,z+(r?a*1.92:0),0,r,0,.3,4.4,2.3]);o.push([box,'#3a3029',x,d.b0+4.5,z,0,r,0,4.3,.5,2.34],[cyl(.42,.42,3.7,14),'#4a4038',x,d.b0+4.1,z,r?Math.PI/2:0,0,r?0:Math.PI/2]);for(const s of[-1,1])for(let n=0;n<6;n++)o.push([ball,'#6a5a4c',x+(r?s*1.19:-1.75+n*.7),d.b0+4.5,z+(r?-1.75+n*.7:s*1.19),0,0,0,.07]);
    const h=t-d.b0-4.7;if(h>.2){const m=addM(new T.BoxGeometry(r?1.9:4,h,r?4:1.9),brickM);m.position.set(x,d.b0+4.7+h/2,z)}}
  // the great furnace: brick below, riveted iron above, four mouths, and a stack that goes up out of sight
  {const x=X0+39,z=22,fb=[];const bx=(w,h,d,y)=>{const m=addM(new T.BoxGeometry(w,h,d),brickM);m.position.set(x,y,z);return m};bx(10,3.1,12,1.55);bx(9.1,1.3,11.1,3.75);
    const sh=addM(new T.CylinderGeometry(3.3,4.35,6.6,20,1),brickM);sh.position.set(x,7.7,z);const st=addM(new T.CylinderGeometry(1.7,2.3,17,16,1),brickM);st.position.set(x,19.4,z);
    for(const[y,R,h]of[[4.55,4.5,.4],[6.4,4,.24],[8.3,3.72,.24],[10.1,3.46,.24],[11.05,3.55,.36],[11.5,2.9,.7],[27.7,2,.5]])fb.push([cyl(R,R,h,20),'#40342c',x,y,z]);for(let i=0;i<20;i++){const a=i*Math.PI/10;fb.push([ball,'#75604e',x+Math.sin(a)*4.5,4.55,z+Math.cos(a)*4.5,0,0,0,.1],[box,'#40342c',x+Math.sin(a)*3.92,7.8,z+Math.cos(a)*3.92,0,a,0,.16,6.6,.14])}
    for(const[a,c,ry]of[[0,1,0],[0,-1,Math.PI],[1,0,Math.PI/2],[-1,0,-Math.PI/2]]){const px=x+a*5.05,pz=z+c*6.05;fb.push([band(.95,.34,.35,1.5,2.4,.5),'#4b3c32',px,0,pz,0,ry],[box,'#40342c',px+a*.12,.3,pz+c*.12,0,ry,0,2.7,.22,.7],[box,'#40342c',px+a*.1,3.05,pz+c*.1,0,ry,0,3.2,.24,.6]);
      const m=new T.Mesh(new T.PlaneGeometry(1.9,2),new T.MeshBasicMaterial({color:0x000000,fog:false}));m.position.set(x+a*5.03,1.32,z+c*6.03);m.rotation.y=ry;world.add(m);const g=glow(0xff7a22,5,null,0);g.position.set(px+a*.7,1.5,pz+c*.7);WMOUTH.push({m,g});for(let i=0;i<5;i++)fb.push([box,'#2c2522',px+a*.05+(c?-.72+i*.36:0),1.3,pz+c*.05+(a?-.72+i*.36:0),0,0,0,.07,1.9,.07])}
    // bellows pipes, and the bridge the ore came over
    for(const[a,q]of[[-1,18.6],[1,25.6]]){fb.push([cyl(.5,.5,3.4,14),'#5d4636',x+a*5.6,5.6,q,0,0,Math.PI/2],[cyl(.62,.62,.3,14),'#40342c',x+a*7.1,5.6,q,0,0,Math.PI/2],[cyl(.62,.62,.3,14),'#40342c',x+a*4.6,5.6,q,0,0,Math.PI/2],[cyl(.5,.5,3,14),'#5d4636',x+a*7.3,7.05,q],[ball,'#5d4636',x+a*7.3,5.6,q,0,0,0,.52])}
    fb.push([box,'#3b2f27',X0+30.6,8.0,11.4,0,0,0,10,.16,1.5]);for(const e of[-.72,.72])fb.push([box,'#3b2f27',X0+30.6,8.9,11.4+e,0,0,0,10,.07,.07],[box,'#3b2f27',X0+30.6,8.35,11.4+e,0,0,0,10,.3,.06]);for(let n=0;n<6;n++)for(const e of[-.72,.72])fb.push([box,'#3b2f27',X0+26.4+n*1.7,8.5,11.4+e,0,0,0,.07,.9,.07]);fb.push([box,'#4a3a2e',X0+33.4,8.5,11.4,0,.1,0,1.5,.8,1],[box,'#3b2f27',X0+37,8.6,13.6,0,.9,0,6,.16,1.5]);addM(bake(fb),ironM)}
  // the great bell, cast and never hung. It lies in the timber cradle they broke the mould around
  {const g=new T.LatheGeometry(new T.SplineCurve([[.02,4.5],[.9,4.5],[1.55,4.2],[1.85,3.4],[2.02,2.3],[2.35,1.25],[3.15,.5],[3.5,.18],[3.42,.02],[3.1,.05]].map(a=>new T.Vector2(...a))).getPoints(50),48),bl=[[g,'#8a6a3c',0,0,0]];for(const[y,R]of[[3.72,1.8],[3.55,1.83],[2.0,2.1],[1.1,2.46],[.95,2.55],[.42,3.27]])bl.push([new T.TorusGeometry(R,.05,6,48),'#a98a50',0,y,0,Math.PI/2]);for(let i=0;i<6;i++){const a=i*Math.PI/3;bl.push([new T.TorusGeometry(.34,.12,7,14),'#8a6a3c',Math.sin(a)*.42,4.62,Math.cos(a)*.42,0,a+Math.PI/2])}for(let i=0;i<30;i++){const a=i*.2094;bl.push([box,'#a98a50',Math.sin(a)*2.01,2.72,Math.cos(a)*2.01,-.08,a,0,.1,i%3?.34:.5,.05]);if(i%3===1)bl.push([box,'#a98a50',Math.sin(a+.1)*2.01,2.8,Math.cos(a+.1)*2.01,-.08,a+.1,0,.2,.08,.05])}
    BELLG.add(addM(bake(bl),stuff({metal:.82,rough:.36,wear:.6,env:1.7}),BELLG));BELLG.position.set(X0+20,.42,58);world.add(BELLG);const w=[];
    for(const a of[-1,1]){for(const c of[-1,1]){w.push([box,TIM[1],X0+20+a*3.7,1.9,58+c*3.7,0,0,0,.42,3.8,.42],[box,TIM[2],X0+20+a*3.7,1.5,58+c*2.5,c*.72,0,0,.24,3,.24],[box,TIM[2],X0+20+a*2.5,1.5,58+c*3.7,0,0,-a*.72,.24,3,.24])}w.push([box,TIM[0],X0+20+a*3.7,3.75,58,0,0,0,.36,.36,8],[box,TIM[0],X0+20,3.35,58+a*3.7,0,0,0,8,.36,.36],[box,TIM[1],X0+20,.2,58+a*2.4,0,0,0,7.8,.42,.5],[box,TIM[0],X0+20+a*3.7,.75,58,0,0,0,.12,1.2,7.4],[box,TIM[0],X0+20,.75,58+a*3.7,0,0,0,7.4,1.2,.12])}addBoth(w)}
  // the drop hammer's guide frame
  {const x=X0+50,z=48,h=[];for(const a of[-1,1]){h.push([box,'#3b322c',x+a*3,3.5,z,0,0,0,1.3,7,3.2],[box,'#4b3f36',x+a*2.28,3.7,z,0,0,0,.24,6.6,.7],[box,'#2d2724',x+a*3,.3,z,0,0,0,1.8,.6,3.8]);for(let n=0;n<8;n++)for(const e of[-1.3,1.3])h.push([ball,'#75604e',x+a*3,.9+n*.8,z+e*1.24,0,0,0,.08])}h.push([box,'#3b322c',x,7.5,z,0,0,0,8.2,1.3,3.4],[cyl(.95,.95,2.6,16),'#4b3f36',x,9.2,z],[cyl(1.15,1.15,.3,16),'#2d2724',x,8.3,z],[cyl(1.15,1.15,.3,16),'#2d2724',x,10.4,z],[cyl(.22,.22,3,10),'#6b4a36',x+1.6,8.9,z,0,0,.9],[box,'#4b443f',x,.03,z,0,0,0,4,.08,4]);addM(bake(h),ironM)}
  addM(bake(o),ironM);
  // the ground outside, the slag heap the loft and deck are built into, and the other dead stacks of the town
  const sq=new T.Shape();sq.moveTo(-190,-190);sq.lineTo(260,-190);sq.lineTo(260,240);sq.lineTo(-190,240);sq.closePath();
  const gs=new T.PlaneGeometry(300,300,1,1).rotateX(-Math.PI/2),gd=addM(bake([[gs,'#241d15']]),stuff({scale:.11,wear:1,bump:.12,rough:.97}),null,false);gd.position.set(X0+34,-.06,36);gd.receiveShadow=true;
  {const n=56,g=new T.PlaneGeometry(130,130,n,n).rotateX(-Math.PI/2),p=g.attributes.position;for(let i=0;i<p.count;i++){const X=p.getX(i)-36,Z=p.getZ(i)-14,h=hill(X0+X,Z,2),inside=X>3&&X<25&&Z>3&&Z<39;p.setX(i,X+X0);p.setZ(i,Z);p.setY(i,inside?-.3:h-.05-(h<.02?.25:0)+(X<-6||Z<-6?(fbm(X*.1+9,Z*.1+9,64,3)-.5)*3.2*sst(0,14,Math.max(-X-6,-Z-6))*Math.min(1,h):0))}g.computeVertexNormals();const m=addM(bake([[g,'#2c241b']]),stuff({scale:.4,wear:1,bump:.14,rough:.97}),null,false);m.receiveShadow=true}
  const fp=[];for(const[x,z,w,h]of[[-26,-66,3.2,36],[6,-84,3.8,46],[46,-72,3,33],[84,-66,3.6,42],[112,-8,3,34],[-70,10,3.4,38],[108,60,3.6,40],[20,140,3.4,36],[-44,110,3,30]]){fp.push([cyl(w*.55,w,h,10),'#fff',X0+x,h/2,z],[cyl(w*.75,w*.7,1.2,10),'#fff',X0+x,h,z],[box,'#fff',X0+x+w*2.4,4.5,z,0,.2,0,w*5,9,w*3]);for(let q=0;q<3;q++)fp.push([cyl(0,w*1.3,3.4,3),'#fff',X0+x+w*(1+q*1.6),10.4,z,0,.5+q,0]);if((x+z)%3===0){const g=glow(0xff7a26,5,null,.4);g.position.set(X0+x,h+1,z)}}addM(bake(fp),basic(0x14140c),null,false);
  const pit=[];for(let i=0;i<150;i++){const x=rnd(-30,96),z=rnd(-30,104);if(x>0&&x<67&&z>1&&z<73)continue;const h=hill(X0+x,z,2);pit.push([X0+x,h+.1,z,rnd(3),rnd(3),rnd(3),rnd(.3,1.5),rnd(.2,.7),rnd(.3,1.4)])}inst(bake([[new T.DodecahedronGeometry(1,0),'#30271e']]),mat,pit,false);
}
const BELLG=new T.Group();
function winterhold(){""")
r("for(const mi of[0,1]){world=WORLDS[mi];const cold=mi===1;\n  if(cold)winterhold();else{","for(const mi of[0,1,2]){world=WORLDS[mi];const cold=mi===1;\n  if(cold)winterhold();else if(mi===2)cinderworks();else{")
r("const WORLDS=[0,1].map(","const WORLDS=[0,1,2].map(")
r("for(const w of wins){if(w.m)continue;const x=mid(w.x),z=mid(w.z),r=w.dx?Math.PI/2:0;fr.push([winG","for(const w of wins){if(w.m)continue;const x=mid(w.x),z=mid(w.z),r=w.dx?Math.PI/2:0;fr.push([winG")
r("for(const q of wins){if(!q.m)continue;const x=mid(q.x)","for(const q of wins){if(q.m!==1)continue;const x=mid(q.x)")
r("for(const d of doors){if(!d.m)continue;const x=d.pos.x","for(const d of doors){if(d.m!==1)continue;const x=d.pos.x")
r("if(!mi)candles.m[0]=candles.length;","if(mi<1)candles.m[0]=candles.length;")
# furniture of the works
r("    if(p.b){for(let i=n0;i<ps.length;i++)",r"""    if(p.t==='iron'){const H=tall[I(p.x,p.z)]-p.b;for(const[R,y,h]of[[.62,.12,.24],[.5,.32,.18],[.3,3.2,5.8],[.4,2.1,.16],[.4,4.4,.16],[.5,5.9,.2],[.66,6.1,.2]])ps.push([cyl(R,R,h,12),'#40352d',x,y,z]);for(let a=0;a<8;a++)ps.push([cyl(.04,.04,5.4,6),'#594a3e',x+Math.sin(a*.785)*.31,3.2,z+Math.cos(a*.785)*.31]);for(const[a,b]of[[1,0],[-1,0],[0,1],[0,-1]])ps.push([box,'#40352d',x+a*.5,5.5,z+b*.5,-b*.7,0,a*.7,.12,1.1,.12])}
    if(p.t==='flask'){for(let i=0;i<3;i++){const a=rnd(-.12,.12),w=1.75-i*.22;ps.push([box,['#4a3a2e','#57442f','#3b2f27'][(p.x+i)%3],x,.22+i*.42,z,0,a,0,w,.36,w*.8],[box,'#2c2420',x,.42+i*.42,z,0,a,0,w+.08,.06,w*.8+.08]);for(const s of[-1,1])ps.push([cyl(.05,.05,.3,6),'#6a5a4c',x+s*(w/2+.1)*Math.cos(a),.22+i*.42,z-s*(w/2+.1)*Math.sin(a),0,a,Math.PI/2])}ps.push([box,'#1a1613',x,1.27,z,0,0,0,.9,.05,.7])}
    if(p.t==='mbell'){const R=rnd(.62,.72),lean=(p.x%3-1)*.07;ps.push([new T.LatheGeometry(new T.SplineCurve([[.02,1.5],[.34,1.48],[.5,1.2],[.56,.75],[.74,.3],[1,.06],[.95,0]].map(a=>new T.Vector2(a[0]*R/.72*.98,a[1]))).getPoints(24),22),p.z%2?'#6f5a34':'#4d5a48',x,.14,z,lean,p.x,lean],[new T.TorusGeometry(.13,.045,6,12),'#6f5a34',x,1.72,z,0,p.x],[box,TIM[1],x,.07,z,0,.3,0,1.8,.14,.3],[box,TIM[0],x,.07,z,0,1.87,0,1.8,.14,.3])}
    if(p.t==='bench'){ps.push([box,'#4a3626',x,.92,z,0,0,0,2,.14,1.5]);for(const a of[-.85,.85])for(const b of[-.6,.6])ps.push([box,'#38281c',x+a,.45,z+b,0,0,0,.14,.9,.14]);ps.push([box,'#38281c',x,.3,z,0,0,0,1.8,.08,1.2]);for(let i=0;i<4;i++){const h=rnd(.12,.34);ps.push([cyl(rnd(.04,.1),rnd(.12,.2),h,12),pick(['#8a6f48','#6b5638','#a08a62']),x-.7+i*.46,1+h/2,z+rnd(-.4,.4)])}ps.push([box,'#8d8478',x+.2,1.01,z+.3,0,.7,0,.6,.03,.06],[box,'#d2c6a4',x-.3,1,z,0,-.3,0,.6,.01,.45]);candle(ps,x+.75,1,z-.5)}
    if(p.t==='coal')for(let i=0;i<46;i++){const a=i*2.4,q=Math.sqrt(i/46)*1.02,h=1.15*(1-q*.85)*rnd(.7,1);ps.push([new T.DodecahedronGeometry(1,0),['#15130f','#1e1a15','#0f0d0b','#2a231b'][i%4],x+Math.sin(a)*q,h*.75,z+Math.cos(a)*q,i,i*2,0,rnd(.17,.34)])}
    if(p.t==='smelt'){ps.push([cyl(1.55,1.7,.18,6),'#463c33',x,.09,z],[cyl(1.2,1.35,.18,6),'#53473b',x,.26,z],[cyl(.55,.85,.6,12),'#38302b',x,.62,z],[new T.LatheGeometry([[0,.1],[.5,.14],[.78,.45],[.86,.62],[.74,.6],[.6,.3],[0,.24]].map(q=>new T.Vector2(...q)),20),'#4b4038',x,.82,z],[cyl(.68,.68,.03,18),'#ffb64a',x,1.3,z]);for(let i=0;i<3;i++){const a=i*2.094+.5;ps.push([box,'#38302b',x+Math.sin(a)*1.18,1.5,z+Math.cos(a)*1.18,Math.cos(a)*-.18,0,Math.sin(a)*.18,.16,2.7,.16])}ps.push([new T.TorusGeometry(.95,.07,6,24),'#4b4038',x,2.78,z,Math.PI/2])}
    if(p.t==='anvil'){ps.push([cyl(1.4,1.55,.14,8),'#3b332d',x,.07,z,0,.39],[cyl(.5,.6,.55,10),'#4a3626',x-.2,.42,z],[box,'#5b554f',x-.2,.8,z,0,.3,0,.6,.2,.42],[box,'#7a736b',x-.2,1.02,z,0,.3,0,1.15,.24,.42],[cyl(.02,.18,.55,12),'#7a736b',x+.55,1.02,z-.24,0,.3,-Math.PI/2],[box,'#4a4038',x+.75,.5,z+.7,0,0,0,.95,1,.85],[box,'#3b332d',x+.75,1.04,z+.7,0,0,0,1.1,.12,1],[cyl(.03,.03,.9,6),'#6a3a22',x-.1,1.2,z+.05,0,.9,Math.PI/2],[box,'#8a837b',x-.42,1.22,z+.3,0,.9,0,.18,.2,.36]);for(let i=0;i<14;i++)ps.push([new T.IcosahedronGeometry(1,0),['#ff9a3a','#e85a16','#2a120a','#c8380c'][i%4],x+.75+rnd(-.35,.35),1.12,z+.7+rnd(-.3,.3),i,0,0,.08]);flames.push([x+.75,1.14,z+.7,.8,0xff8a32],[x+.55,1.12,z+.6,.5,0xffb050],[x+.95,1.12,z+.82,.55,0xff6a20])}
    if(p.t==='crucible'){ps.push([new T.LatheGeometry([[0,0],[.75,.02],[.95,.4],[.98,1.1],[1.1,1.16],[1.1,1.28],[.86,1.24],[.8,.5],[0,.3]].map(q=>new T.Vector2(...q)),24),'#3d342e',x,.05,z]);for(const s of[-1,1])ps.push([box,'#4a3f36',x+s*1.25,.85,z,0,0,0,.2,1.7,.5],[cyl(.1,.1,.5,10),'#6a5a4c',x+s*1.1,1.05,z,0,0,Math.PI/2]);ps.push([new T.TorusGeometry(.36,.035,6,20),'#6a5a4c',x+1.5,1.05,z,0,Math.PI/2]);for(let i=0;i<9;i++)ps.push([new T.DodecahedronGeometry(1,0),'#2a231b',x+Math.sin(i*.7)*1.2,.08,z+Math.cos(i*.7)*1.2,i,i,0,.16])}
    if(p.b){for(let i=n0;i<ps.length;i++)""")
# light: gas lamps with a sick green flame
r("// lanterns along the graveyard wall\n",r"""// the works are lit by gas
{world=WORLDS[2];const lg=bake([[box,'#352c26',0,.02,.02,0,0,0,.16,.5,.06],[cyl(.025,.025,.55,6),'#4b4038',0,.12,.28,Math.PI/2],[cyl(.025,.025,.2,6),'#4b4038',0,.2,.54],[cyl(.11,.08,.05,8),'#4b4038',0,.3,.54],[new T.TorusGeometry(.15,.014,5,14),'#4b4038',0,.62,.54,Math.PI/2],...[0,1,2,3].map(i=>[cyl(.01,.01,.36,4),'#4b4038',Math.sin(i*1.57)*.14,.46,.54+Math.cos(i*1.57)*.14]),[cyl(.03,.18,.14,8),'#4b4038',0,.7,.54]]),M4=[];
  for(const[x,z,dx,dz]of[[2,21,-1,0],[2,27,-1,0],[2,33,-1,0],[17,26,1,0],[17,34,1,0],[9,34,0,1],[9,20,0,-1],[17,20,1,0],[13,4,-1,0],[13,11,-1,0],[13,17,-1,0],[19,3,0,-1],[25,6,1,0],[25,12,1,0],[25,17,1,0],[18,18,0,1],[19,25,-1,0],[21,20,0,-1],[28,20,0,-1],[31,24,1,0],[22,27,0,1],[30,27,0,1],[19,29,0,-1],[25,29,0,-1],[31,33,1,0],[22,34,0,1],[2,13,-1,0],[2,18,-1,0],[11,17,1,0],[7,18,0,1],[2,8,-1,0],[4,2,0,-1],[9,2,0,-1],[11,5,1,0],[27,4,-1,0],[31,10,1,0],[27,14,-1,0],[31,18,1,0]]){const X=x+OW;if(kind[I(X+dx,z+dz)]!==WALL)continue;const m=mount(X,z,dx,dz,.95),y=m.y+(z>28&&x>18?2.35:2.75),g=new T.Object3D();g.position.set(m.x,y,m.z);g.rotation.y=m.ry;g.updateMatrix();M4.push(g.matrix);const s=glow(0xf6dc8c,1.8,null,.36);s.position.set(m.x-dx*.54,y+.46,m.z-dz*.54);flames.push([s.position.x,y+.33,s.position.z,.36,0xffe6a0]);const t={p:s.position,s,k:1.8,ph:rnd(9)};LAMPS.push(t);torches.push(t)}
  const im=new T.InstancedMesh(lg,ironM,M4.length);M4.forEach((m,i)=>im.setMatrixAt(i,m));im.frustumCulled=false;world.add(im);world=scene}
// lanterns along the graveyard wall
""")
r("for(const mi of[0,1]){const g=new T.InstancedBufferGeometry(),pl=new T.PlaneGeometry(1,1);","for(const mi of[0,1,2]){const g=new T.InstancedBufferGeometry(),pl=new T.PlaneGeometry(1,1);")
r("  const at=[],ti=[];for(const f of flames){if(mapAt(f[0]/2)!==mi)continue;","  if(mi===2){const[cx,cz]=MAPS[2].caul.map(mid);for(let i=0;i<6;i++)flames.push([cx+Math.sin(i*1.05)*1.1,.12,cz+Math.cos(i*1.05)*1.1,.5,0xff8a32])}\n  const at=[],ti=[];for(const f of flames){if(mapAt(f[0]/2)!==mi)continue;")
# shutters instead of oak or ice
r("if(d.m){const c=[];for(let i=0;i<26;i++)","if(d.m===2){const c=[];for(let i=0;i<13;i++)c.push([box,i%2?'#4d3d31':'#5b483a',0,.2+i*.335,0,.12,0,0,3.7,.36,.09]);const g2=[];for(const x of[-1.1,0,1.1])g2.push([box,'#2c2522',x,2.1,.02,0,0,0,.12,4.2,.2]);g2.push([box,'#2c2522',0,.12,0,0,0,0,3.8,.24,.26]);d.bits=c;d.iron=g2;addM(bake(c),ironM,d.mesh);addM(bake(g2),ironM,d.mesh)}else if(d.m){const c=[];for(let i=0;i<26;i++)")
r("sigil(d.m?0x9fe0ff:0xff3a24,1.9,d.mesh);q.position.set(0,2.1,s*(d.m?.62:.24))","sigil([0xff3a24,0x9fe0ff,0xffa030][d.m],1.9,d.mesh);q.position.set(0,2.1,s*(d.m===1?.62:.24))")
r("rnd(1.5,4.6)*(d.m?.5:1),side*rnd(2.6,6.2)*(d.m?.7:1))","rnd(1.5,4.6)*(d.m===1?.5:1),side*rnd(2.6,6.2)*(d.m===1?.7:1))")
r("t:.34+(d.m?rnd(.1):","t:.34+(d.m===1?rnd(.1):")
r("add(q,d.m?crysM:woodM);if(!d.m)for(const q of d.iron)","add(q,[woodM,crysM,ironM][d.m]);if(d.m!==1)for(const q of d.iron)")
r("  if(d.m){play('crack',{p:d.pos,v:.8,rate:.6});","  if(d.m===1){play('crack',{p:d.pos,v:.8,rate:.6});")
r("if(d.m){puff(p,0xcdeaff,90,8,.26,1,8,2);smoke(p,6,0xb4c8dc,2,1.2,.5);play('shatter',{v:.8})","if(d.m===1){puff(p,0xcdeaff,90,8,.26,1,8,2);smoke(p,6,0xb4c8dc,2,1.2,.5);play('shatter',{v:.8})")
r("flash(p,d.m?0x8fe0ff:0xff5a45,5)","flash(p,[0xff5a45,0x8fe0ff,0xffa040][d.m],5)")
# books and bottles
r("['wyrm',26,31,-1,0]].map(([i,x,...q])=>[i,x+OX,...q])]){","['wyrm',26,31,-1,0]].map(([i,x,...q])=>[i,x+OX,...q]),...[['frost',17,29,1,0],['bone',2,22,-1,0],['chain',11,34,0,1],['fire',17,18,0,1],['swarm',25,14,1,0],['saw',19,20,-1,0],['ember',31,30,1,0],['hex',2,17,-1,0],['barrage',11,9,1,0],['wyrm',27,6,-1,0]].map(([i,x,...q])=>[i,x+OW,...q])]){")
r("['hearth',OX+21,22,0,1]]){world","['hearth',OX+21,22,0,1],['stone',OW+25,16,1,0],['quick',OW+20,27,0,1],['swift',OW+21,34,0,1],['well',OW+2,3,-1,0],['phoenix',OW+11,15.0,1,0],['cinder',OW+27,12,-1,0]]){world")
r("  hearth:{name:'Hearthfire',","  cinder:{name:'Cinderblood',cost:2000,col:'#ffb03a',note:'Running metal cannot burn you, and whatever hits you catches fire'}, // Cinderworks only\n  hearth:{name:'Hearthfire',")
r("if(id!==(wint()?'communion':'hearth')&&!has(id))","if(!['communion','hearth','cinder'].some((q,n)=>q===id&&n!==mapId)&&!has(id))")

# 5. the machinery: light the furnace, pour the channels, drop the hammer
r("const RITE=[{",r"""const WX=OW*2,CHAN=[
  {lever:[33.6,54.4],rects:[[24,25.2,40,50.4,0,1,0],[4,24.6,50.4,51.6,-1,0,10.4],[24.6,36,50.4,51.6,1,0,10.4]]},
  {lever:[45.6,28.8],rects:[[26,34,22.4,23.6,-1,0,0],[44,52,22.4,23.6,1,0,0]]},
  {lever:[49.4,60.4],rects:[[46.4,47.6,58,70,0,1,0]]}];
const POUR={cost:500,cold:8,hot:16,rest:32},DROP={cost:750,blows:5,every:1.45,rest:30,x0:47.8,x1:52.2,z0:45.8,z1:50.2};
const WK={heat:0,ram:null};
{world=WORLDS[2];const ir=[],bank=[];
  CHAN.forEach((c,ci)=>{c.i=ci;c.u={uT,dt:{value:noiseT},f:{value:0},h:{value:0}};const M_=new T.ShaderMaterial({uniforms:c.u,polygonOffset:true,polygonOffsetFactor:-2,polygonOffsetUnits:-2,
      vertexShader:'attribute float d;varying float vd;varying vec2 q;varying float vx;void main(){vd=d;vec4 w=modelMatrix*vec4(position,1.);q=w.xz;vx=uv.x;gl_Position=projectionMatrix*viewMatrix*w;}',
      fragmentShader:'varying float vd;varying vec2 q;varying float vx;uniform float uT,f,h;uniform sampler2D dt;void main(){float n=texture2D(dt,q*.16+vec2(0.,vd*.0)+vec2(uT*.011,uT*-.008)).b,m=texture2D(dt,q*.43-uT*.03).b,on=smoothstep(f+.2,f-.9+n*.8,vd)*h,e=smoothstep(.0,.16,min(vx,1.-vx));float cr=smoothstep(.4,.62,n*.65+m*.45);vec3 hot=mix(vec3(3.2,1.25,.22),vec3(1.5,.2,.02),cr)*(.55+.45*e)+vec3(2.2,1.7,.7)*pow(max(0.,1.-cr),3.)*e;vec3 cold=vec3(.018,.014,.011)*(.5+m)+vec3(.5,.06,.01)*smoothstep(.62,.8,m)*h*.5;gl_FragColor=vec4(mix(cold,hot,on),1.);}'});
    c.lt=[];
    for(const[x0,x1,z0,z1,dx,dz,l0]of c.rects){const w=x1-x0,d=z1-z0,g=new T.PlaneGeometry(w,d,1,1).rotateX(-Math.PI/2),p=g.attributes.position,a=[];const uv=g.attributes.uv;for(let i=0;i<4;i++){const X=p.getX(i),Z=p.getZ(i);a.push(l0+(dx?X*dx+w/2:Z*dz+d/2));uv.setX(i,dx?(Z+d/2)/d:(X+w/2)/w)}g.setAttribute('d',new T.Float32BufferAttribute(a,1));const m=new T.Mesh(g,M_);m.position.set(WX+(x0+x1)/2,.022,(z0+z1)/2);world.add(m);
      for(const s of[-1,1])ir.push([box,'#332b25',WX+(x0+x1)/2+(dz?s*(w/2+.13):0),.035,(z0+z1)/2+(dx?s*(d/2+.13):0),0,0,0,dz?.26:w,.09,dx?.26:d]);for(let n=0,L=dx?w:d;n<L/2;n++)ir.push([box,'#4a4038',WX+(dx?x0+1+n*2:(x0+x1)/2),.05,dz?z0+1+n*2:(z0+z1)/2,0,0,0,dx?.1:1.9,.05,dz?.1:1.9]);
      for(let n=0,L=dx?w:d,N=Math.max(1,Math.round(L/6));n<N;n++){const k=(n+.5)/N*L,X=WX+(dx?(dx>0?x0+k:x1-k):(x0+x1)/2),Z=dz?z0+k:(z0+z1)/2,s2=glow(0xff7a22,5,null,.5),t={p:V(X,.9,Z),s:s2,k:5,ph:rnd(9),off:true,c:0xff7a26,d:l0+k};s2.position.set(X,.55,Z);torches.push(t);c.lt.push(t)}}
    const[lx,lz]=c.lever,X=WX+lx;ir.push([box,'#3b322b',X,.45,lz,0,0,0,.5,.9,.42],[box,'#2b2521',X,.06,lz,0,0,0,.8,.12,.7],[cyl(.24,.24,.12,14),'#5a4b3e',X,.98,lz,Math.PI/2]);const g=new T.Group();addM(bake([[cyl(.035,.045,1.05,8),'#7a6a58',0,.52,0],[ball,'#8a2a18',0,1.08,0,0,0,0,.1]]),ironM,g);g.position.set(X,.98,lz);g.rotation.x=-.75;world.add(g);c.arm=g;const lamp=glow(0xffa030,.9,null,.7);lamp.position.set(X,1.02,lz+.25);c.lamp=lamp;posts.push({x:X,z:lz,r:.42});
    c.use={type:'pour',c,pos:V(X,1.3,lz),reach:2.3};uses.push(c.use)});
  // where the first channel leaves the wall
  ir.push([box,'#3b322b',WX+24.6,1.1,40.3,.5,0,0,1.9,.24,1.5],[box,'#4b3c32',WX+24.6,1.9,40.1,0,0,0,2.4,.4,.7],[box,'#0c0705',WX+24.6,1.35,40.08,0,0,0,1.3,.8,.3]);addM(bake(ir),ironM);
  const ram=new T.Group();addM(bake([[box,'#57504a',0,.9,0,0,0,0,3.9,1.8,2.9],[box,'#7d746b',0,.12,0,0,0,0,4.1,.26,3.1],[box,'#3b322c',0,2.1,0,0,0,0,2.6,.7,2],[cyl(.3,.3,5,14),'#8d857c',0,4.6,0],...[-1,0,1].map(a=>[box,'#3b322c',a*1.2,.95,1.47,0,0,0,.2,1.5,.08])]),ironM,ram);ram.position.set(WX+50,4.7,48);world.add(ram);WK.ram=ram;world=scene}
const HAM={type:'ham',pos:V(WX+45.2,1.3,50.8),reach:2.4};uses.push(HAM);
{world=WORLDS[2];addM(bake([[box,'#3b322b',HAM.pos.x,.5,50.8,0,0,0,.5,1,.5],[box,'#2b2521',HAM.pos.x,.06,50.8,0,0,0,.8,.12,.8],[new T.TorusGeometry(.3,.04,8,20),'#8a2a18',HAM.pos.x,1.35,50.8],[box,'#8a2a18',HAM.pos.x,1.35,50.8,0,0,0,.56,.05,.05],[box,'#8a2a18',HAM.pos.x,1.35,50.8,0,0,0,.05,.56,.05],[cyl(.05,.05,.5,8),'#4b4038',HAM.pos.x,1.15,50.8]]),ironM);posts.push({x:HAM.pos.x,z:50.8,r:.42});HAM.lamp=glow(0xffa030,.9,null,.7);HAM.lamp.position.set(HAM.pos.x,1.35,51.05);world=scene}
const FURN={type:'furn',pos:V(WX+39,1.3,15.1),reach:2.8};uses.push(FURN);
const wks=()=>S.wk||(S.wk={ch:CHAN.map(()=>({t:0,cd:0,f:0,n:0})),h:0,ht:0,hcd:0,k:0});
const inRect=(r,x,z,m)=>x>WX+r[0]-m&&x<WX+r[1]+m&&z>r[2]-m&&z<r[3]+m,along=(r,x,z)=>r[6]+(r[4]?r[4]>0?x-WX-r[0]:r[1]-(x-WX):z-r[2]);
function pour(i,free){const q=wks().ch[i],c=CHAN[i];q.t=free||(S.furn?POUR.hot:POUR.cold);q.cd=q.t+POUR.rest;q.f=0;q.n++;const p=V(c.lt[0].p.x,1,c.lt[0].p.z);play('chains',{p:c.use.pos,v:.9,rate:.8,gap:0});play('gust',{p,v:.9,rate:.5,gap:0});hiss(300,2600,1.6,.32,.5);SND.fire();flash(p,0xff7a22,6);puff(p,0xffb040,60,5,.16,1,6);if(!calm)S.shake=Math.max(S.shake,.2)}
function lightFurnace(){S.furn=1;S.furnT=0;S.shake=.5;const p=V(WX+39,2,15.4);play('ember',{p,v:1,rate:.6,gap:0});play('bigboom',{v:.9,rate:.55,gap:0});play('roar',{p:V(WX+39,8,22),v:.7,rate:.4,wet:.8,gap:0});SND.boom(p);flash(p,0xff8a2a,9);puff(p,0xffa040,140,8,.26,1.4,2,2);later(.9,()=>SND.bell());later(1.6,()=>play('chains',{v:.6,rate:.5,wet:.8}));banner('The furnace is lit','Every channel will pour, for twice as long, and the hammer will fall')}
function crushAt(){const p=V(WX+50,.3,48);play('slam',{p,v:1.2,rate:.55,gap:0});play('bigboom',{p,v:.8,rate:.8,gap:0});ring(p,0xffb060,7,.5);puff(p,0xffc070,50,9,.13,.6,8,1);smoke(p,5,0x4a4238,2.6,1.1,.5);const d=P.pos.distanceTo(p);if(!calm)S.shake=Math.max(S.shake,.5*clamp(1.2-d/18,0,1));
  const v0=via;for(const z of[...zeds]){if(z.dead||z.air>0||z.pos.y>1.5)continue;const x=z.pos.x-WX,q=z.pos.z,inn=x>DROP.x0-.3&&x<DROP.x1+.3&&q>DROP.z0-.3&&q<DROP.z1+.3;if(inn){via='press';if(z.type==='boss'){hurt(z,z.max*.04,{});z.stun=Math.max(z.stun,2.2)}else if(z.big){hurt(z,z.max*.4,{});z.stun=Math.max(z.stun,1.6)}else{wkKill();hurt(z,1e9,{free:true});earn(40)}}else if(Math.hypot(x-50,q-48)<6&&!z.big)z.stun=Math.max(z.stun,.9)}via=v0;
  const x=P.pos.x-WX,q=P.pos.z;if(x>DROP.x0&&x<DROP.x1&&q>DROP.z0&&q<DROP.z1&&P.fy<1){S.burnt=S.time;S.how2='You were standing under the hammer';hitPlayer(45,{pos:p})}}
const wkKill=()=>{const w=wks();if(++w.k>=40)chal('slag')};
function stepWorks(dt){
  if(!works()){return}const w=wks(),t=S.time;WK.heat+=((S.furn?1:0)-WK.heat)*Math.min(1,dt*.7);const v0=via;
  if(S.round>0&&S.time>14&&P.pos.distanceTo(CHAN[0].use.pos)<9&&w.ch[0].n===0)tip1('pour','That lever pours molten iron across the floor. Anything that crosses it burns, and so do you');
  CHAN.forEach((c,i)=>{const q=w.ch[i];q.cd=Math.max(0,q.cd-dt);if(q.t>0){q.t-=dt;q.f+=dt*9;const on=q.t>0;
      for(const z of zeds){if(z.dead||z.state!=='chase'||z.rise>0||z.air>0||z.gone>0||z.type==='garg'||z.type==='wraith'||z.pos.y>.8)continue;const r=c.rects.find(r=>inRect(r,z.pos.x,z.pos.z,.22)&&along(r,z.pos.x,z.pos.z)<q.f);if(!r)continue;via='cast';
        if(z.type==='boss'){if(z.pn!==i*1e3+q.n){z.pn=i*1e3+q.n;hurt(z,z.max*.05,{});z.stun=Math.max(z.stun,2.6);puff(chest(z),0xffb040,60,6,.2,.9,5);banner('The metal has him','Hit him now')}}
        else if(z.big){z.burn=2;z.bd=Math.max(z.bd,z.max*.12);z.slow=Math.max(z.slow,.6);if(Math.random()<dt*20)puff(V(z.pos.x+rnd(-.4,.4),.3,z.pos.z+rnd(-.4,.4)),0xffa040,2,2,.14,.6,-2)}
        else{z.molt=1;wkKill();puff(V(z.pos.x,.3,z.pos.z),0xffb040,26,3.4,.15,.8,4);play('iBurn',{p:z.pos,v:.7,gap:.08});hurt(z,1e9,{free:true});earn(40)}}
      via=v0;const me=on&&P.fy<.6&&c.rects.some(r=>inRect(r,P.pos.x,P.pos.z,.05)&&along(r,P.pos.x,P.pos.z)<q.f);if(me&&!has('cinder')&&!(S.moltT>S.time)){S.moltT=S.time+.8;S.burnt=S.time;S.how2='You stepped into running metal';hitPlayer(16,{});puff(V(P.pos.x,.3,P.pos.z),0xffa040,24,3,.14,.6,-2)}
      if(Math.random()<dt*26){const o=pick(c.lt);if(o.d<q.f)puff(V(o.p.x+rnd(-2.4,2.4)*(c.rects[0][4]||i===0?1:.2),.15,o.p.z+rnd(-.5,.5)*(i===2?5:1)),pick([0xffb040,0xff7a22]),1,.8,.07,1.3,-2.2)}
      if((q.s=(q.s||0)-dt)<0){q.s=rnd(.5,.9);const o=c.lt.reduce((a,b)=>b.p.distanceTo(P.pos)<a.p.distanceTo(P.pos)?b:a);play('iFire',{p:o.p,v:.3,rate:.5,vary:.3,gap:0})}
      if(!on){const o=c.lt[0].p;play('iRime',{p:o,v:.4,rate:.6});smoke(o,4,0x5a5448,1.8,1.4,.4)}}
    c.arm.rotation.x+=((q.t>0?.75:-.75)-c.arm.rotation.x)*Math.min(1,dt*7)});
  if(w.h>0){w.ht+=dt;const T0=DROP.every,k=w.ht/T0,y=k<.62?.05+4.65*Math.min(1,(k/.62))**1.6:k<.86?4.7:4.7-4.65*((k-.86)/.14)**2;WK.ram.position.y=w.h===DROP.blows&&k<.62?4.7:y;if(w.ht>=T0){w.ht=0;w.h--;WK.ram.position.y=.05;crushAt();if(!w.h)w.hcd=DROP.rest}}
  else{w.hcd=Math.max(0,w.hcd-dt);WK.ram.position.y=Math.min(4.7,WK.ram.position.y+dt*1.6)}
  if(S.furn&&(S.furnT=(S.furnT||0)+dt)<4&&!calm)S.shake=Math.max(S.shake,.07);if(S.furn&&Math.random()<dt*16)puff(V(WX+39+rnd(-1,1),28,22+rnd(-1,1)),pick([0xff8a30,0xffb050]),1,2,.3,3.4,-1.5)}
function drawWorks(dt,t){if(mapId!==2)return;const on=S&&mode!=='title',w=on&&S.wk,F=on?WK.heat:mode==='title'?1:0;if(!on||!S.furn&&WK.heat>.01&&mode==='play'&&S.time<.5)WK.heat=0;
  CHAN.forEach((c,i)=>{const q=w?w.ch[i]:null,h=mode==='title'?(i?0:1):q&&q.t>0?Math.min(1,q.t/1.6):0;c.u.h.value+=(h-c.u.h.value)*Math.min(1,dt*(h?8:1.3));c.u.f.value=mode==='title'?99:q?q.t>0?q.f:99:0;for(const o of c.lt){o.off=!(c.u.h.value>.06&&(mode==='title'||q&&(q.f>o.d||q.t<=0)));o.k=5.5*c.u.h.value;o.s.material.opacity=.5*c.u.h.value}
    const rdy=q&&q.cd<=0&&(i===0||S.furn);c.lamp.visible=!!rdy;c.lamp.material.opacity=.5+.3*Math.sin(t*4+i)});
  HAM.lamp.visible=!!(on&&S.furn&&w&&w.hcd<=0&&w.h===0);
  WMOUTH.forEach((o,i)=>{const k=F*(1+.14*Math.sin(t*9+i*2)+.08*Math.sin(t*23+i));o.m.material.color.setRGB(3*k+.02,.95*k+.004,.16*k);o.g.material.opacity=.55*k;o.g.scale.setScalar(4.6+k*1.2)});
  BELLG.rotation.x=(WK.ring||0)*.035*Math.sin(t*5.2);WK.ring=Math.max(0,(WK.ring||0)-dt*.3)}
const RITE=[{""")
r("  4:{say:'The crown is heavy',","  4:{say:'The crown is heavy',")
r("}],GRAVE=[34,0,57],","""},{
  1:{say:'It was cast and never rung',tell:'Light the great furnace'},
  2:{say:'The fire wants more than coal',tell:'Let running metal take the dead',need:15},
  3:{say:'Something rattles in the furnace',tell:'Take it from the north mouth',at:()=>[WX+39,0,15],use:'take what the fire left',go(){play('hammer',{v:.9,rate:.5});SND.bell();flash(V(WX+39,1.4,15),0xffa040,5);riteNext(4,.1)}},
  4:{say:'A tongue for the bell',tell:'Hang it in the great bell on the casting floor',at:()=>[WX+25.4,0,58],use:'hang the tongue',sub:'Then keep the dead off the casting floor while it rings',go(){startFin('peal')}},
}],GRAVE=[34,0,57],""")
r("return(wint()?q===4:q===6)","return(mapId?q===4:q===6)")
r("const p=wint()?icy[","const p=mapId===2?z.molt?V(WX+39,3,z.pos.z<22?15.6:28.4):null:wint()?icy[")
r("const n=S.qn,col=wint()?0x9fe0ff:0xb58cff,","const n=S.qn,col=RCOL[mapId],")
r("function riteNext(q,wait)","const RCOL=[0xb58cff,0x9fe0ff,0xffa040];\nfunction riteNext(q,wait)")
r("banner(wint()?'The ice remembers them':'It burns brighter','Half way')","banner(['It burns brighter','The ice remembers them','The furnace roars'][mapId],'Half way')")
r("S.qd=0;riteNext(wint()?3:5,.2)","S.qd=0;riteNext(mapId?3:5,.2)")
r("  const a=S.fin?null:q.at&&","  if(mapId===2&&S.q===1&&S.furn&&!(S.qw>0)&&!S.fin){S.qn=0;riteNext(2,2.5)}\n  const a=S.fin?null:q.at&&")
r("let v=null;if(!mapId){","let v=null;if(mapId===2){if(S.q===3)v=[WX+39,1.15,15.5]}else if(!mapId){")
r("candleG.visible=!mapId;crownG.visible=!!mapId;","candleG.visible=!mapId;crownG.visible=wint();tongueG.visible=mapId===2;")
r("  if(v){relicG.position.set(...v);if(wint()){","  if(v&&mapId===2){relicG.position.set(...v);tongueG.rotation.y=t*.8;tongueG.position.y=.1*Math.sin(t*2)}else if(v){relicG.position.set(...v);if(wint()){")
r("riteBeam.material.color.setHex(wint()?0x9fe0ff:0xb58cff);","riteBeam.material.color.setHex(RCOL[mapId]);")
r("const riteBeam=glow(","const tongueG=new T.Group();relicG.add(tongueG);tongueG.add(new T.Mesh(bake([[cyl(.05,.07,.9,10),'#b08a4a',0,.45,0],[ball,'#b08a4a',0,-.02,0,0,0,0,.19,.24,.19],[new T.TorusGeometry(.09,.028,6,14),'#b08a4a',0,.98,0]]),new T.MeshStandardMaterial({vertexColors:true,metalness:.8,roughness:.3,emissive:0xff5a10,emissiveIntensity:.8})));glow(0xff9a3a,2.2,tongueG,.45);\nconst riteBeam=glow(")
# the ending: hold the casting floor while the bell rings for the first time
r("say:k==='mass'?'The Last Mass':'The King Walks'};","say:{mass:'The Last Mass',rest:'The King Walks',peal:'The First Peal'}[k]};")
r("/* ---- the ending: hold the chapel","const FPOS=k=>k==='peal'?V(WX+20,3.2,58):V(mid(28),2.4,mid(8));\n/* ---- the ending: hold the chapel")
r("  else{const i0=I(at(P.pos.x),at(P.pos.z)),goal=","  else if(k==='peal'){banner('The first peal','Hold the casting floor until it has rung itself out');const p=FPOS(k);WK.ring=1.6;SND.bell();SND.toll();later(1.6,()=>SND.bell());play('bigboom',{v:.8,rate:.6});flash(p,0xffa040,9);ring(p,0xffb060,14,1.2);puff(p,0xffb040,130,9,.28,1.3,1,2);if(!calm)S.shake=.5;pour(0,12)}\n  else{const i0=I(at(P.pos.x),at(P.pos.z)),goal=")
r("if(F.k==='mass'){const inn=roomIdx()===5;","if(F.k!=='rest'){const pl=F.k==='peal',inn=roomIdx()===(pl?CAST:5);")
r("F.say=inn?'The Last Mass':'Get back to the chapel';","F.say=inn?pl?'The First Peal':'The Last Mass':pl?'Get back to the bell':'Get back to the chapel';if(pl){WK.ring=Math.max(WK.ring||0,.5+F.p*.7);if((F.bt=(F.bt??3)-dt)<0){F.bt=3.4-1.2*F.p;const q=FPOS(F.k);play('bell',{p:q,v:.75,rate:.62,wet:.6,gap:0});ring(q,0xffb060,7,1.1)}}")
r("loseFin('The candle goes out','Light it again in a later round')","loseFin(...(pl?['The bell falls quiet','Hang the tongue again in a later round']:['The candle goes out','Light it again in a later round']))")
r("F.v=v;const p=V(mid(28),2.6,mid(8));SND.bell();","F.v=v;const p=FPOS(F.k);if(pl){pour(0,9);SND.toll()}SND.bell();")
r("ring(p,0xb58cff,9,.9);flash(p,0xb58cff,6);banner(['','A voice joins','A second voice','A third voice','The fourth'][v],","ring(p,RCOL[mapId],9,.9);flash(p,RCOL[mapId],6);banner(pl?['','It finds its note','Louder','The whole works hums','They can hear it in the town'][v]:['','A voice joins','A second voice','A third voice','The fourth'][v],")
r("p=k==='mass'?V(mid(28),2.4,mid(8)):V(S.fin.x,1,S.fin.z);","p=k==='rest'?V(S.fin.x,1,S.fin.z):FPOS(k);if(k==='peal')WK.ring=4;")
r("ring(p,wint()?0x9fe0ff:0xb58cff,18,1.4)","ring(p,RCOL[mapId],18,1.4)")
r("banner(k==='mass'?'It is finished':'The ice closes over him','')","banner({mass:'It is finished',rest:'The ice closes over him',peal:'It rings'}[k],'')")
r("...(S.endK==='mass'?['Five voices stop'","...(S.endK==='peal'?['The bell is quiet again','It only wanted to be heard once']:S.endK==='mass'?['Five voices stop'")
# hooks
r("stepToll(dt);stepRite(dt)}","stepToll(dt);stepWorks(dt);stepRite(dt)}")
r("  stepGloom(dt,t);stepSaints(dt,t);torchL","  drawWorks(dt,t);stepGloom(dt,t);stepSaints(dt,t);torchL")
r("l.distance=15-7*gloom;l.color.setHex(M().torch);l.position.set(o.p.x","l.distance=15-7*gloom;l.color.setHex(o.c||M().torch);l.position.set(o.p.x")
r("chal(wint()?'king':'boss')","chal(['boss','king','founder'][mapId])")
r("  mass:{name:'The Last Mass',","  slag:{name:'Slag',say:'Destroy 40 of the dead with running metal or the hammer in one run',pay:30},\n  founder:{name:'Broken Mould',say:'Destroy the Bellfounder in the Cinderworks',pay:50},\n  peal:{name:'The First Peal',say:'Learn what the five skulls want in the Cinderworks, and finish it',pay:75},\n  mass:{name:'The Last Mass',")
r("const DEATHS={","const DEATHS={cast:'ash',press:'crush',")
r("relR:S.relR,tr:S.tr},map:mapId","relR:S.relR,tr:S.tr,furn:S.furn},map:mapId")
r("function howItEnded(){const z=S.kl;if(!S.down)return'';","function howItEnded(){const z=S.kl;if(!S.down)return'';if(S.burnt&&S.how2&&S.moltK)return S.how2;")
r("  if(S.hp>0)return;\n  if(has('phoenix'))","  if(has('cinder')&&z&&z.g&&!z.dead){z.burn=3;z.bd=Math.max(z.bd,25+S.round*12);puff(chest(z),0xffa040,18,3,.14,.6,-1)}\n  if(S.hp>0)return;S.moltK=S.burnt===S.time;\n  if(has('phoenix'))")
r("const usable=u=>","const usable=u=>u.type==='furn'?works()&&!S.furn:u.type==='pour'||u.type==='ham'?works():")
r("    if(u.type==='rope'){a=","""    if(u.type==='furn'){a=`${k}: light the great furnace`;c='It feeds the channels and lifts the hammer'}
    if(u.type==='pour'){const q=wks().ch[u.c.i];if(u.c.i&&!S.furn){a='The channel is cold';c='Light the great furnace first'}else if(q.t>0)a='It is running';else if(q.cd>0)a=`Filling again, ${Math.ceil(q.cd)}`;else{a=`${k}: pour the iron, ${POUR.cost}`;c=`Burns whatever crosses it for ${S.furn?POUR.hot:POUR.cold} seconds, you too`}}
    if(u.type==='ham'){const w=wks();if(!S.furn){a='The hammer has no steam';c='Light the great furnace first'}else if(w.h>0)a='Stand clear';else if(w.hcd>0)a=`Building steam, ${Math.ceil(w.hcd)}`;else{a=`${k}: drop the hammer, ${DROP.cost}`;c=`${DROP.blows} blows between the frames. Do not stand there`}}
    if(u.type==='rope'){a=""")
r("  if(u.type==='rope'){startToll();","""  if(u.type==='furn')lightFurnace();
  if(u.type==='pour'){const q=wks().ch[u.c.i];if(u.c.i&&!S.furn||q.cd>0||q.t>0)SND.no();else if(pay(POUR.cost))pour(u.c.i)}
  if(u.type==='ham'){const w=wks();if(!S.furn||w.h>0||w.hcd>0)SND.no();else if(pay(DROP.cost)){w.h=DROP.blows;w.ht=.4;play('chains',{p:HAM.pos,v:1,rate:.6,gap:0});hiss(600,3000,1,.3,.6)}}
  if(u.type==='rope'){startToll();""")
# sound, tint and light of its own
r("[65.4,98,155.6],[77.8,116.5,146.8]]];","[65.4,98,155.6],[77.8,116.5,146.8]],[[87.3,103.8,130.8],[77.8,98,116.5],[92.5,110,138.6],[69.3,82.4,103.8]]];")
r("conv.buffer=hall(mapId)","conv.buffer=hall(wint()?1:0)")
r("const w=crypt?.012:wint()?","const w=crypt?.012:works()?.03+.02*g+.15*WK.heat*clamp(1.25-Math.hypot(P.pos.x-WX-39,P.pos.z-22)/30,0,1):wint()?")
r("setTargetAtTime((wint()?420:240)+g","setTargetAtTime((works()?95:wint()?420:240)+g")
r("wint()?pick([['howl',{...o,v:.09,rate:.8}]","works()?pick([['chains',{...o,v:.16,rate:.55}],['creak',{...o,v:.14,rate:.42}],['slam',{...o,v:.08,rate:.5}],['groan',{...o,v:.08,rate:.6}],['bell',{...o,v:.035,rate:.42}],['drip',{...o,v:.2}],['hammer',{...o,v:.07,rate:.6}]]):wint()?pick([['howl',{...o,v:.09,rate:.8}]")
r("m.color.setHSL(W?rnd(.54,.62):rnd(),.25,rnd(.72,.9))","m.color.setHSL(mapId===2?rnd(.05,.1):W?rnd(.54,.62):rnd(),mapId===2?.32:.25,mapId===2?rnd(.52,.72):rnd(.72,.9))")
s=s.replace("hemi.intensity=(wint()?.6:.3)","hemi.intensity=(wint()?.6:works()?.5:.3)")
r("window.gravewick={","window.gravewick={CHAN,HAM,FURN,WK,wks,pour,lightFurnace,stepWorks,WX,works,")
