# ================= SPELLS, DRAUGHT, EVENTS =================
r("  // paired: a rapid spell in the staff","""  // only found in Winterhold
  spear:{map:1,name:'Frostspear',up:['Glacial Spear','Frostfang','Worldpiercer'],col:0x8fe0ff,mana:12,rate:.8,dmg:190,cost:1700,note:'Runs enemies through and freezes them. Frozen enemies take double damage from everything'},
  aurora:{map:1,way:'both',name:'Aurora Veil',up:['Borealis','Crown of the North','The Long Night'],col:0x5dffb4,mana:34,rate:1.3,dmg:62,cost:2400,note:'A wall of northern light that burns and slows whatever crosses it'},
  avalanche:{map:1,way:'both',name:'Avalanche',up:['Landslide','Mountainfall','The White Death'],col:0xd6ecff,mana:36,rate:1.3,dmg:210,cost:3200,note:'A snowball that grows as it rolls, and rolls down stairs too'},
  // paired: a rapid spell in the staff""")
r("spells:['fire','hex','saw','wyrm']}","spells:['fire','hex','saw','wyrm','spear']}")
r("spells:['ember','needle','gale','barrage']}","spells:['ember','needle','gale','barrage','aurora','avalanche']}")
r("r.spells.filter(i=>i!=='bolt'&&!S","r.spells.filter(i=>i!=='bolt'&&here(i)&&!S")
r("const rarity=id=>","const here=id=>!SPELLS[id].map||mapId===SPELLS[id].map; // some spells belong to one map\nconst rarity=id=>")
r(".spells.filter(i=>i!=='bolt')),tier:0}",".spells.filter(i=>i!=='bolt'&&here(i))),tier:0}")
r("note:'Rise once when you fall'},","note:'Rise once when you fall'},\n  hearth:{name:'Hearthfire',cost:2000,col:'#ff8a3a',note:'Cold cannot touch you, and enemies beside you catch fire'}, // Winterhold only")
r("  king:{name:'Thaw'","  storm:{name:'Weathered',say:'Get through a Whiteout round in Winterhold',pay:25},\n  king:{name:'Thaw'")
r("  ley:{name:'Ley Storm'","  white:{name:'Whiteout',say:'The blizzard will not stop, but every kill warms you'},\n  ley:{name:'Ley Storm'")
r("r===7?'fog':r>=7","r===7?(mapId?'white':'fog'):r>=7")
r("filter(k=>k!==S.lastEvent)","filter(k=>k!==S.lastEvent&&k!==(mapId?'fog':'white'))")
r("  S.round++;if(S.round>4","  if(S.event==='white')chal('storm');S.round++;if(S.round>4")
r("chill:0,boss:false","chill:0,cold:0,storm:0,stormT:35,wx:0,boss:false")
r("if(S.event==='fog'&&!S.down)S.hp=","S.cold=Math.max(0,S.cold-(S.event==='white'?35:8));if(S.event==='fog'&&!S.down)S.hp=")
# ================= CREATURES =================
r("const eyeB=new T.IcosahedronGeometry(.0165,1)","""// ---- Winterhold's own dead ----
const ICE=col('#a9dcf2',.1),ICED=col('#4f8db5',.15),FURW=col('#b9c4cc'),FURG=col('#5d564e'),NAVY=col('#1a2849'),STEELB=col('#71869a',1),LEA=col('#3b2a1e'),DEADB=col('#7f97a3'),HAIR=col('#cfd8dc');
const fuzz=(x,y,z)=>.014*Math.sin(x*52+y*17)*Math.sin(z*47+y*21)+.008*Math.sin(y*70+x*31),spk=(x,y,z,a,b,r)=>add(cap(x,y,z,a[0],a[1],a[2],b[0],b[1],b[2],r,.003),ICE,.012);
// the Winter King: plate, a wolfskin mantle, a crown and beard of ice
const kgB=(x,y,z)=>{const X=Math.abs(x);robe(x,y,z,NAVY,{w:1,r:.22,f:.2,s:3,hem:.12});add(cap(x,y,z,0,1.45,-.03,0,1.72,-.03,.1,.085),DEADB,.03);add(ell(X,y,z,0,1.26,.02,.29,.31,.225),STEELB,.012);add(cap(X,y,z,0,1.02,.2,0,1.44,.2,.03,.018),STEELB,.03);for(let i=0;i<4;i++)add(Math.hypot(Math.hypot(x*.88,z)-(.215+i*.022),y-(1.02-i*.075))-.034,i%2?NAVY:STEELB,.008);
  if(z>.08&&X<.2&&y<.86)add(bx(x,y,z,0,.55,.26+(.9-y)*.17,.13-(.8-y)*.03,.3,.014),X<.03?ICED:STEELB,.008);
  if(z<.1&&y<1.5)add(Math.max(Math.abs(z+.2+(1.5-y)*.2+.02*Math.sin(x*22+y*2))-.022,X-(.27+(1.5-y)*.17),.07+.04*Math.sin(x*19)-y)*.75,mixc(NAVY,HEM,sst(.5,.05,y)*.6),.01);
  add(ell(X,y,z,.13,1.5,-.05,.29,.13,.25)+fuzz(x,y,z)*1.5,FURW,.03);add(ell(x,y,z,0,1.38,-.2,.27,.24,.13)+fuzz(x,y,z)*1.5,FURW,.05);add(sph(x,y,z,0,1.3,.235,.05),ICE,.008);for(let i=0;i<5;i++){const a=(i-2)*.16;spk(x,y,z,[a*.9,1.45,-.24],[a*2.1,1.76-Math.abs(i-2)*.09,-.46],.034)}};
const kgH=(x,y,z)=>{headBase(x,y,z,0,BONE);const r=Math.hypot(x*1.05,z+.025);add(Math.max(Math.abs(r-.175)-.012,Math.abs(y-.115)-.032)*.8,STEELB,.01);for(let i=0;i<9;i++){const a=i*.698,t=i===0?.6:i%2?.32:.44;spk(x,y,z,[Math.sin(a)*.168,.12,Math.cos(a)*.17-.025],[Math.sin(a)*.215,.12+t,Math.cos(a)*.215-.035],.031)}add(sph(x,y,z,0,.125,.165,.026),col('#6fe0ff'),.004);
  for(let i=-3;i<4;i++)spk(x,y,z,[i*.034,-.15,.105-Math.abs(i)*.012],[i*.043,-.4-(3-Math.abs(i))*.06,.15],.027);for(const s of[-1,1])add(cap(x,y,z,s*.14,.05,-.06,s*.2,-.32,-.09,.04,.015)+fuzz(x,y,z)*.4,HAIR,.02)};
const kgU=(x,y,z)=>{add(cap(x,y,z,0,-.05,0,0,-.38,0,.075,.055),STEELB);add(ell(x,y,z,0,.03,0,.17,.13,.165),STEELB,.012);add(Math.hypot(Math.hypot(x,z)-.15,y+.03)-.018,ICED,.01);for(let i=0;i<3;i++)spk(x,y,z,[0,.09,(i-1)*.07],[x>0?.07:-.07,.33-Math.abs(i-1)*.08,(i-1)*.13],.032);add(sph(x,y,z,0,-.36,0,.072),STEELB,.01)};
// draugr: horned helms, mail and furs
const dgA=(x,y,z)=>{add(cap(x,y,z,0,1.42,-.03,0,1.72,-.02,.085,.075),DEADB,.03);robe(x,y,z,LEA,{w:.93,r:.185,f:.18,s:6,hem:.5});shoulders(x,y,z,LEA,.12);add(ell(Math.abs(x),y,z,.1,1.46,-.03,.25,.135,.21)+fuzz(x,y,z),FURG,.03);belt(x,y,z,.95,.195,col('#241812'),.034);add(bx(x,y,z,0,.95,.225,.055,.05,.02),STEEL,.004);for(let i=0;i<3;i++)spk(x,y,z,[(i-1)*.12,.55,.22],[(i-1)*.125,.36-.05*(i%2),.235],.02)};
const dgB=(x,y,z)=>{const m=Math.sin(x*95+Math.floor(y*32)*2)*Math.sin(z*95)*.004;add(cap(x,y,z,0,1.42,-.02,0,1.72,-.01,.09,.08),DEADB,.02);robe(x,y,z,[.17,.2,.24,.75],{w:.95,r:.19+m,f:.16,s:8,hem:.56});const X=Math.abs(x);shoulders(x,y,z,[.17,.2,.24,.75],.12);add(ell(X,y,z,.245,1.49,-.01,.12,.085,.13),RUST,.008);add(Math.max(Math.abs(x*.75+(y-1.2)*.6)-.035,Math.abs(Math.hypot(x*.86,z)-.2)-.02,Math.abs(y-1.2)-.26)*.7,LEA,.008);belt(x,y,z,.97,.2,LEA,.036);add(Math.max(ell(x,y,z,0,1.56,-.04,.2,.09,.18)+fuzz(x,y,z),1.47-y),FURG,.02);cut(ell(x,y,z,.1,1.18,.2,.05,.09,.06),GORE,.01)};
const dgH=(x,y,z)=>{headBase(x,y,z,1,DEADB);const X=Math.abs(x);add(Math.max(ell(x,y,z,0,.055,-.025,.175,.2,.2),.045-y),STEEL,.008);add(bx(x,y,z,0,.03,.185,.017,.1,.014),STEEL,.006);add(Math.hypot(Math.hypot(x*1.12,z+.025)-.187,y-.06)-.015,RUST,.006);add(chain(X,y,z,[[.15,.13,-.02],[.26,.15,.0],[.325,.25,.03],[.32,.38,.06]],.045,.008),BONE,.012);for(let i=-2;i<3;i++)spk(x,y,z,[i*.036,-.16,.1],[i*.045,-.32-(2-Math.abs(i))*.05,.13],.022)};
const dgK=(x,y,z)=>{headBase(x,y,z,0,DEADB);const f=fuzz(x,y,z)*.5;add(Math.max(ell(x,y,z,0,.08,-.055,.168,.16,.18)+f,z-.1),HAIR,.015);for(const s of[-1,1])add(cap(x,y,z,s*.13,.02,-.06,s*.17,-.3,-.05,.045,.012)+f,HAIR,.02);add(chain(x,y,z,[[0,-.14,.115],[0,-.28,.145],[0,-.44,.13]],.085,.012)+f,HAIR,.03);for(const s of[-1,1])add(cap(x,y,z,s*.055,-.09,.15,s*.11,-.2,.15,.022,.008)+f,HAIR,.015)};
const dgU=(x,y,z)=>{add(cap(x,y,z,0,0,0,0,-.35,0,.075,.048),DEADB);add(Math.max(Math.hypot(x,z)-.1,Math.abs(y+.02)-.1)+fuzz(x,y,z),FURG,.02);add(Math.max(Math.hypot(x,z)-.07,Math.abs(y+.28)-.05),LEA,.01);add(Math.hypot(Math.hypot(x,z)-.068,y+.28)-.012,STEEL,.006)};
// the seer: a stag's skull and antlers
const seer=(x,y,z)=>{const X=Math.abs(x);add(ell(X,y,z,0,.06,-.02,.13,.14,.17),BONE);add(cap(X,y,z,0,0,.08,0,-.13,.31,.085,.045),BONE,.05);cut(ell(X,y,z,.07,.03,.12,.04,.036,.06),PIT,.012);cut(ell(X,y,z,.02,-.13,.34,.016,.03,.04),PIT,.01);add(cap(x,y,z,0,-.1,-.05,0,-.32,-.05,.07,.07),HEM,.04);
  add(chain(X,y,z,[[.07,.15,-.03],[.16,.3,-.1],[.27,.42,-.1],[.33,.6,-.02]],.032,.01),BONE,.02);for(const[a,b]of[[[.13,.26,-.08],[.12,.44,.08]],[[.2,.35,-.1],[.17,.56,-.06]],[[.28,.45,-.09],[.4,.5,-.02]]])add(cap(X,y,z,...a,...b,.02,.004),BONE,.014)};
// the wolf: deep chest, thick ruff, brush tail, a spine of ice
const WF=col('#8d9ba6'),WD=col('#3c4754'),WL=col('#d5dfe6');
const wfB=(x,y,z)=>{const X=Math.abs(x),f=fuzz(x,y,z)*1.2,c=mixc(WL,mixc(WF,WD,sst(.7,.88,y)),sst(.48,.66,y));add(ell(X,y,z,0,.63,.2,.18,.24,.29)+f,c);add(cap(X,y,z,0,.68,.1,0,.68,-.45,.15,.115)+f,c,.08);add(ell(X,y,z,.07,.62,-.46,.1,.18,.16)+f,c,.05);add(ell(X,y,z,0,.76,.4,.2,.23,.17)+f*1.7,mixc(c,WL,.35),.07);add(cap(X,y,z,0,.8,.38,0,.9,.56,.13,.1)+f,c,.05);
  add(chain(x,y,z,[[0,.72,-.55],[0,.74,-.78],[0,.6,-1],[0,.5,-1.14]],.055,.03)-.045*sst(.0,.3,-z-.6)*sst(1.2,.9,-z)+f,c,.04);for(let i=0;i<8;i++){const Z=.3-i*.105;spk(x,y,z,[0,.84-Math.max(0,-Z)*.08,Z],[0,1.02-Math.abs(i-3)*.018,Z-.1],.026)}};
const wfH=(x,y,z)=>{const X=Math.abs(x),f=fuzz(x,y,z)*.5,c=mixc(WL,WF,sst(-.06,.08,y));add(ell(X,y,z,0,.01,-.02,.13,.125,.15)+f,c);add(ell(X,y,z,.09,-.04,-.04,.08,.12,.1)+f,WL,.04);add(cap(X,y,z,0,-.015,.1,0,-.05,.32,.068,.042),c,.04);add(sph(X,y,z,0,-.03,.36,.024),PIT,.01);add(cap(X,y,z,.03,-.085,.03,.012,-.14,.27,.042,.024),WL,.03);cut(ell(X,y,z,0,-.095,.23,.045,.022,.13),GORE,.01);for(let i=0;i<5;i++){const Z=.33-i*.045,w=.022+i*.006;add(cap(X,y,z,w,-.07,Z,w,-.112+(i%2)*.012,Z,.009,.002),TOOTH,.003)}cut(sph(X,y,z,.075,.045,.115,.022),PIT,.01);add(cap(X,y,z,.075,.1,-.03,.095,.225,-.045,.047,.006),WD,.02);cut(cap(X,y,z,.08,.12,.0,.095,.2,-.02,.02,.004),GORE,.01)};
const wfL=(x,y,z)=>{add(cap(x,y,z,0,.04,0,0,-.2,-.05,.085,.05)+fuzz(x,y,z)*.6,WF);add(cap(x,y,z,0,-.2,-.05,0,-.42,.03,.04,.03),WL,.02);add(ell(x,y,z,0,-.47,.065,.052,.032,.082),WL,.02);for(const a of[-.03,0,.03])add(cap(x,y,z,a,-.47,.13,a,-.488,.17,.01,.003),PIT,.004)};
const HB2=[[-.4,-.52,-.3],[.4,.46,.3]],dUp=await lod(dgU,[-.19,-.44,-.19],[.19,.16,.19],.0145);
const wGeo=[{body:await lod(dgA,[-.46,.05,-.44],[.46,1.78,.46],.0215,hang),head:await lod(dgH,...HB2,.0135),up:dUp,fore:foreG[0],leg:legG},{body:await lod(dgB,[-.46,.05,-.44],[.46,1.78,.46],.0215,hang),head:await lod(dgK,[-.27,-.56,-.3],[.27,.36,.27],.0125),up:dUp,fore:foreG[0],leg:legG}];wGeo.push({...wGeo[0],head:wGeo[1].head},{...wGeo[1],head:wGeo[0].head});
const seerG={...zGeo[1],head:await lod(seer,[-.46,-.36,-.24],[.46,.66,.42],.0135)};
const kingG={body:await lod(kgB,[-.62,-.02,-.72],[.62,1.88,.62],.0245,hang),head:await lod(kgH,[-.27,-.64,-.3],[.27,.78,.27],.0135),up:await lod(kgU,[-.26,-.48,-.26],[.26,.42,.26],.016),fore:foreG[1],leg:legG};
const wolfG={body:await lod(wfB,[-.28,.3,-1.24],[.28,1.14,.78],.0175),head:await lod(wfH,[-.22,-.24,-.24],[.22,.28,.42],.011),leg:await lod(wfL,[-.14,-.54,-.17],[.14,.17,.2],.013)};
const bladeG=(()=>{const o=new T.OctahedronGeometry(1);return bake([[o,'#bfe9ff',0,-.42,.98,0,0,0,.115,.035,.86],[o,'#e8f8ff',0,-.42,.9,0,0,0,.05,.05,.7],[box,'#5d7186',0,-.42,.16,0,0,0,.42,.08,.09],[cyl(.026,.03,.4,8),'#2a1c14',0,-.42,-.05,Math.PI/2],[ball,'#7fdcff',0,-.42,-.27,0,0,0,.055]])})();
const axeG=(()=>{const s=new T.Shape();s.moveTo(0,-.05);s.quadraticCurveTo(.14,-.06,.24,-.19);s.quadraticCurveTo(.3,0,.24,.19);s.quadraticCurveTo(.14,.06,0,.05);s.closePath();return bake([[cyl(.02,.024,1,7),'#4a2e1d',0,-.42,.3,Math.PI/2],[ext(s,.05,.012),'#8b9aa8',0,-.42,.68,0,-Math.PI/2,0],[ext(s,.05,.012),'#8b9aa8',0,-.42,.68,0,Math.PI/2,0]])})();
{ // his statue has stood in the courtyard longer than anyone remembers
  const st=stuff({def:'SCULPT',scale:1.3,bump:.02,wear:.7,rough:.9}),q=new T.Group(),mk=(geo,x,y,z,p)=>{const g=geo[0].clone(),c=g.attributes.color.array.slice(),n=c.length/3;for(let i=0;i<n;i++){const l=clamp((c[i*3]+c[i*3+1]+c[i*3+2])/3,.05,.6),k=.16+l*.5;c[i*3]=k*.86;c[i*3+1]=k*.96;c[i*3+2]=k*1.08}g.setAttribute('color',new T.BufferAttribute(c,3));g.setAttribute('met',new T.BufferAttribute(new Float32Array(n),1));g.setAttribute('sway',new T.BufferAttribute(new Float32Array(n),1));const m=addM(g,st,p||q);m.position.set(x,y,z);return m};
  mk(kingG.body,0,0,0);mk(kingG.head,0,1.77,.03).rotation.x=.12;for(const s of[-1,1]){const u=mk(kingG.up,s*.31,1.47,0);u.rotation.set(-.75,0,-s*.12);const f=mk(kingG.fore,0,-.355,0,u);f.rotation.set(-.55,0,-s*.62);mk(legG,s*.095,.62,0)}
  const b=addM(bake([[new T.OctahedronGeometry(1),'#8fa0b4',0,.42,.62,0,0,0,.1,.62,.03],[box,'#8fa0b4',0,.98,.62,0,0,0,.42,.07,.08],[cyl(.03,.03,.34,8),'#8fa0b4',0,1.15,.62]]),mat,q);b.castShadow=true;q.scale.setScalar(1.75);q.position.set((OX+17)*2,1.23,60);WORLDS[1].add(q)}
const eyeB=new T.IcosahedronGeometry(.0165,1)""")
r("const pool={zed:[],hound:[],abbot:[],caster:[],bloat:[],boss:[]},","const pool={},")
r("const p=pool[type].pop();if(p){","const pk=type+mapId,p=(pool[pk]||(pool[pk]=[])).pop(),dog=type==='hound'||type==='wolf',W=mapId;if(p){")
r("G=type==='zed'?pick(zGeo):BIG[type]?abbotG:type==='caster'?zGeo[1]:type==='bloat'?bloatG:houndG,m=zedMat(),z={type,","G=type==='zed'?pick(W?wGeo:zGeo):type==='boss'&&W?kingG:type==='abbot'&&W?wGeo[1]:BIG[type]?abbotG:type==='caster'?(W?seerG:zGeo[1]):type==='bloat'?bloatG:type==='wolf'?wolfG:houndG,m=zedMat(),z={type,pk,dog,")
r("if(type==='zed')m.color.setHSL(rnd(),.25,rnd(.72,.9)).multiplyScalar(1.25);","if(type==='zed')m.color.setHSL(W?rnd(.5,.65):rnd(),.25,rnd(.72,.9)).multiplyScalar(1.25);")
r("if(type==='hound'){z.head=put(","if(dog){z.head=put(")
r("if(a0(G))m.side=T.DoubleSide}","m.side=T.DoubleSide}"); r("const a0=G=>G!==houndG;\n","")
r("const hd=type==='hound',ex=","const hd=dog,ex=")
r("z.scale=type==='boss'?2.35:","z.scale=type==='boss'?(W?2.45:2.35):type==='wolf'?1.2:")
r("if(type==='caster'){m.color.setRGB(.62,.42,1.05);z.orb=new T.Mesh(orbG,orbM(HEXC));z.orb.position.set(0,1.32,.62);z.orb.add(glow(HEXC,7,z.orb,.5));","if(type==='caster'){const HEXC=W?0x6fd8ff:0xb86bff;if(W)m.color.setRGB(.6,.8,1.05);else m.color.setRGB(.62,.42,1.05);z.orb=new T.Mesh(orbG,orbM(HEXC));z.orb.position.set(0,1.32,.62);z.orb.add(glow(HEXC,7,z.orb,.5));")
r("  if(type==='boss'){z.halo=sigil(0xffb638","""  if(W&&(BIG[type]||type==='zed'&&Math.random()<.4)){z.arm=addM(type==='boss'?bladeG:axeG,type==='boss'?crysM:mat,z.arms[1].fore);if(type==='boss'){const l=glow(0x6fd0ff,1.1,z.arm,.4);l.position.set(0,-.42,.9)}}
  if(type==='boss'&&!W){z.halo=sigil(0xffb638""")
r("if(type==='boss'){if(mapId)z.m.color.setRGB(.5,.85,1.6);else z.m.color.setRGB(1.5,.62,.45);z.halo.material.color.setHex(M().halo).multiplyScalar(1.5)}","if(type==='boss'&&!mapId){z.m.color.setRGB(1.5,.62,.45);z.halo.material.color.setHex(M().halo).multiplyScalar(1.5)}if(z.arm)z.arm.visible=true;if(type==='wolf'){z.alpha=S.alpha===false;S.alpha=true;z.scale=z.alpha?1.62:rnd(1.12,1.26);z.g.scale.setScalar(z.scale);if(z.alpha)z.max=z.hp*=3.2;z.cool=rnd(1,2.6)}")
s=s.replace("pool[z.type].push(z)","pool[z.pk].push(z)")
for a in ["z.type==='hound'","z.type!=='hound'"]:
    s=s.replace(a,"z.dog" if '===' in a else "!z.dog")
r("({abbot:7,boss:45,hound:.6,","({abbot:7,boss:45,hound:.6,wolf:.7,")
r("z.speed=type==='hound'?6:","z.speed=type==='hound'?6:type==='wolf'?6.2:")
r("bk:0,lift:0,","bk:0,frz:0,leap:0,dash:0,stag:0,rage:false,lift:0,")
r("hound:[[.36,.34],[-.42,.34]]};","hound:[[.36,.34],[-.42,.34]],wolf:[[.36,.34],[-.42,.34]]};")
r("hitPlayer(z.dog?28:40,z)","hitPlayer(z.type==='wolf'?22:z.dog?28:40,z)")
r("z.dead+=dt;const k=Math.min(1,z.dead/.55);","z.dead+=dt;if(z.arm&&z.dead>.7)z.arm.visible=false;const k=Math.min(1,z.dead/.55);")
r("puff(c,z.dog?0x7fe6ff:0xff6a3a,","if(z.frz>0){puff(c,0xcdeaff,46,7,.2,.7,8,2);hiss(6500,1400,.3,.3*place(c)[1],2)}puff(c,z.dog?0x7fe6ff:mapId?0x8fc8ff:0xff6a3a,")
r("smoke(c,o.head?3:2,0x4a1214,","smoke(c,o.head?3:2,mapId?0x5f7488:0x4a1214,")
r("if(o.head)dmg*=2;if(z.type==='boss')","if(o.head)dmg*=2;if(z.frz>0)dmg*=z.type==='boss'?1.25:2;if(z.type==='boss')")
r("z.stun=Math.max(0,z.stun-dt);","z.stun=Math.max(0,z.stun-dt);z.frz-=dt;z.stag-=dt;")
r("z.bud=Math.min(z.max*.05,z.bud+z.max*.03*dt); // he can lose 3% of his health a second at most","{const k=z.stag>0;z.bud=Math.min(z.max*(k?.1:.05),z.bud+z.max*(k?.08:.03)*dt)} // a boss can lose 3% of his health a second at most, 8% while staggered")
r("z.type==='boss'?bossMind(z,dt,dx,dz,dist):null;","z.type==='boss'?(mapId?kingMind:bossMind)(z,dt,dx,dz,dist):z.type==='wolf'?wolfMind(z,dt,dx,dz,dist,sp):null;")
r("    if(z.what==='spikes')for(let i=0;i<(angry?7:5);i++)spike(i*.42);\n","")
r("mapId?0x6fc8ff:0xff8a2a,1.3)","0xff8a2a,1.3)")
r("mapId?'spikes':dist<16&&'wave',","dist<16&&'wave',")
r("curse(o,aimAt(o),10,14+Math.min(26,S.round))","curse(o,aimAt(o),10,14+Math.min(26,S.round),mapId?0x6fd8ff:HEXC)")
r("if(hit)hitPlayer(q.dmg,{pos:","if(hit&&mapId&&!has('hearth'))S.chill=1.5;if(hit)hitPlayer(q.dmg,{pos:")
r("if(z?.wight){S.chill=2;","if(z?.type==='wolf'&&!has('hearth'))S.chill=Math.max(S.chill,.8);if(z?.wight&&!has('hearth')){S.chill=2;")
# the king's and wolves' minds; ice eruptions become a shared piece
i=s.index("function spike(wait){");j=s.index("function shockwave(z){")
s=s[:i]+"""const markIce=(x,z,R,T0,end)=>{const y=groundAt(x,z),m=sigil(0x7fd0ff,3.6,null,1.8);m.rotation.x=-Math.PI/2;m.position.set(x,y+.06,z);const k=R/1.8;fxAdd(m,T0,(dt,f)=>{m.rotation.z+=dt*5;m.scale.setScalar(k*(.5+.5*(1-f.t/T0)))},()=>{m.material.dispose();end(y)})};
const iceHit=(x,y,z,R,dmg)=>{if(Math.hypot(P.pos.x-x,P.pos.z-z)<R&&Math.abs(P.fy-y)<1.6)hitPlayer(dmg,{pos:V(x,0,z)})};
function iceBurst(x,z,y=groundAt(x,z),R=1.75,dmg=32){const g=new T.Mesh(iceG,iceM),k0=R/1.75;g.scale.setScalar(k0);g.position.set(x,y-2.2,z);g.rotation.y=rnd(6);hiss(5000,700,.3,.24*place(g.position)[1],2);puff(V(x,y+.4,z),0xbfe6ff,20,5,.18,.5,8,3);iceHit(x,y,z,R,dmg);fxAdd(g,.9,(dt,f)=>{const k=1-f.t/.9;g.position.y=y+(k<.12?-2+k/.12*2:k>.7?-(k-.7)/.3*2.4:0)},null)}
const later=(t,fn)=>fxAdd(new T.Group(),t+.001,()=>{},()=>{if(!S.down)fn()});
function spike(wait){later(wait,()=>{const x=P.pos.x,z=P.pos.z;tone(900,300,.7,.08,'triangle');markIce(x,z,1.8,.85,y=>iceBurst(x,z,y))})} // marks the ground under the player, then ice bursts through
function icicle(x,z,wait){later(wait,()=>{if(solidAt(x,z))return;markIce(x,z,1.5,1,y=>{puff(V(x,y+.3,z),0xdcf2ff,26,6,.2,.6,8,3);hiss(4500,500,.3,.3*place(V(x,0,z))[1],1.5);iceHit(x,y,z,1.5,28)});const m=new T.Mesh(shardG,iceSM);m.scale.set(4.5,4.5,4.5);const y=groundAt(x,z);fxAdd(m,1,(dt,f)=>m.position.set(x,y+.6+f.t*f.t*22,z))})}
function lane(x,z,y,ux,uz,len,w,T0,col){const m=new T.Mesh(keep('lane',()=>new T.PlaneGeometry(1,1)),new T.MeshBasicMaterial({map:glowT,color:col,transparent:true,opacity:.1,blending:T.AdditiveBlending,depthWrite:false,fog:false}));m.material.color.multiplyScalar(2.4);m.rotation.set(-Math.PI/2,0,Math.atan2(-uz,ux));m.scale.set(len*1.25,w,1);m.position.set(x+ux*len/2,y+.09,z+uz*len/2);fxAdd(m,T0,(dt,f)=>m.material.opacity=.25+.75*(1-f.t/T0),()=>m.material.dispose())} // a warning strip on the floor
function kingMind(z,dt,dx,dz,dist){ // cleave, charge, falling ice, ice underfoot, and a howl for his wolves
  z.cool-=dt;const angry=z.hp<z.max*.5;
  if(angry&&!z.rage){z.rage=true;z.cast=0;z.dash=0;z.stun=1.2;startStorm(45);SND.bell();banner('He calls the blizzard','The fires are out. Light one and fight beside it');for(let i=0;i<2;i++)spawnZed('wolf');return{mv:0}}
  if(z.dash>0){z.dash-=dt;const v=15.5*dt,X=z.pos.x+z.ux*1.15,Z=z.pos.z+z.uz*1.15;
    if(solidAt(X,Z,z.pos.y)){z.dash=0;if(z.ran>2.5){z.stun=z.stag=3.2;z.cool=.6;S.shake=.5;SND.boom(z.pos);puff(V(X,z.pos.y+1.5,Z),0xcdeaff,80,9,.26,1,8,3);smoke(V(X,z.pos.y+1,Z),6,0xb4c8dc,2,1.2,.6);banner('He is stunned','Hit him now, he takes far more damage')}return{mv:0}}
    z.pos.x+=z.ux*v;z.pos.z+=z.uz*v;z.ran+=v;puff(V(z.pos.x,z.pos.y+.3,z.pos.z),0xcfe4ff,3,3,.2,.6,5,1.5);if(!z.struck&&Math.hypot(P.pos.x-z.pos.x,P.pos.z-z.pos.z)<1.95&&Math.abs(P.fy-z.pos.y)<2){z.struck=true;hitPlayer(48,z);P.vx+=z.ux*13;P.vz+=z.uz*13}return{mv:7}}
  if(z.cast>0){z.cast-=dt;if(z.cast>0)return{mv:0};z.cool=angry?rnd(1.6,2.6):rnd(2.6,4);const y=z.pos.y;
    if(z.what==='cleave'){SND.boom(z.pos);S.shake=.25;for(const a of angry?[-.42,0,.42]:[0])for(let i=1;i<11;i++){const c=Math.cos(a),s2=Math.sin(a),ux=z.ux*c-z.uz*s2,uz=z.ux*s2+z.uz*c,x=z.pos.x+ux*(1+i*1.7),q=z.pos.z+uz*(1+i*1.7);if(!clearLine(z.pos.x,z.pos.z,x,q))break;later(i*.07,()=>iceBurst(x,q,undefined,1.35,34))}}
    if(z.what==='charge'){z.dash=1.7;z.ran=0;z.struck=false;hiss(400,2400,.8,.5,.8)}
    if(z.what==='rain')for(let i=0;i<(angry?16:11);i++){const a=rnd(6.28),q=i%4?rnd(2,8):0;later(i*.13,()=>icicle(P.pos.x+Math.sin(a)*q,P.pos.z+Math.cos(a)*q,0))}
    if(z.what==='roots')for(let i=0;i<(angry?7:5);i++)spike(i*.42);
    if(z.what==='howl'){for(let i=0;i<(angry?3:2);i++)spawnZed('wolf')}return{mv:0}}
  if(z.cool>0||S.down||dist>26)return null;
  const near=Math.abs(P.fy-z.pos.y)<1,o=[z.direct&&near&&'cleave',z.direct&&near&&dist>5&&'charge',z.direct&&near&&dist>5&&'charge','rain','roots',liveOf('wolf')<3&&'howl'].filter(k=>k&&k!==z.what);if(!o.length)return null;
  z.what=pick(o);const w=z.what,T0=z.cast=w==='charge'?1.05:w==='cleave'?.95:.9;z.ux=dx/dist;z.uz=dz/dist;
  if(w==='cleave')for(const a of angry?[-.42,0,.42]:[0])lane(z.pos.x,z.pos.z,z.pos.y,z.ux*Math.cos(a)-z.uz*Math.sin(a),z.ux*Math.sin(a)+z.uz*Math.cos(a),19,2.6,T0,0x7fd8ff);if(w==='charge')lane(z.pos.x,z.pos.z,z.pos.y,z.ux,z.uz,24,4.6,T0,0xff6a5a);
  if(w==='howl')howl(z.pos,.5);else tone(w==='charge'?60:90,w==='charge'?240:200,T0,.35,'sawtooth',place(z.pos)[0]);puff(V(z.pos.x,z.pos.y+3,z.pos.z),0xbfe6ff,30,4,.2,.8,2);return{mv:0}}
const howl=(p,v=.3)=>{const[a,k]=place(p);for(const d of[0,.06])tone(260*(1+d),520*(1+d),.7,v*k*.5,'triangle',a);setTimeout(()=>{for(const d of[0,.06])tone(520*(1+d),330*(1+d),1.3,v*k*.5,'triangle',a)},650)};
function wolfMind(z,dt,dx,dz,dist,sp){ // a pack circles just out of reach, and one or two leap at a time
  z.cool-=dt;const ux=dx/dist,uz=dz/dist;if(z.alpha&&(z.hw=(z.hw??5)-dt)<0){z.hw=9;howl(z.pos);for(const q of zeds)if(q.type==='wolf')q.cool=Math.min(q.cool,rnd(.5))}
  if(z.leap>0){z.leap-=dt;const k=1-z.leap/.55;z.lift=Math.sin(Math.max(0,k)*Math.PI)*1.05+dt*4;const nx=z.pos.x+z.ux*12.5*dt,nz=z.pos.z+z.uz*12.5*dt;if(!solidAt(nx+z.ux*.4,nz+z.uz*.4,z.pos.y+z.lift)){z.pos.x=nx;z.pos.z=nz}if(!z.struck&&dist<1.35&&Math.abs(P.fy-z.pos.y-z.lift)<1.5){z.struck=true;hitPlayer(z.alpha?34:22,z)}if(z.leap<=0){z.lift=0;z.cool=rnd(1.8,3.4);z.stun=.35}return{mv:8}}
  if(z.cast>0){z.cast-=dt;if(z.cast<=0){const t=.42;let a=dx+P.vx*t*.6,b=dz+P.vz*t*.6;const l=Math.hypot(a,b)||1;z.ux=a/l;z.uz=b/l;z.leap=.55;z.struck=false;hiss(300,900,.3,.4*place(z.pos)[1],2,place(z.pos)[0])}return{mv:0}}
  if(z.lu||S.down||!z.direct)return null;const pack=liveOf('wolf'),busy=zeds.reduce((n,q)=>n+(!q.dead&&q.type==='wolf'&&q!==z&&(q.leap>0||q.cast>0)),0);
  if(z.cool<=0&&dist>2&&dist<7.5&&busy<(S.round<8?1:2)&&Math.abs(P.fy-z.pos.y)<1.4){z.cast=.42;return{mv:0}}
  if(pack<2||dist>9)return null;if(Math.random()<dt*.25)z.side*=-1;const R=5.4+(z.ph%1)*1.4,q=clamp((dist-R)*.7,-1,1),mx=ux*q-uz*z.side,mz=uz*q+ux*z.side,l=Math.hypot(mx,mz)||1,k=sp*.72;const x0=z.pos.x,z0=z.pos.z;z.pos.x+=mx/l*k*dt;z.pos.z+=mz/l*k*dt;if(solidAt(z.pos.x+mx/l*.5,z.pos.z+mz/l*.5,z.pos.y)){z.pos.x=x0;z.pos.z=z0;z.side*=-1}return{mv:k}}
"""+s[j:]
r("z.body.rotation.x=Math.sin(ph*1.2)*.08;z.head.rotation.x=-hit*.6;return true}","z.body.rotation.x=Math.sin(ph*1.2)*.08;z.head.rotation.x=-hit*.6;if(z.type==='wolf'){const c=z.cast>0?1:0;z.body.position.y=-.16*c;z.body.rotation.x+=c*.12-(z.leap>.28?.4:z.leap>0?-.25:0);if(z.leap>0)z.legs.forEach((l,i)=>l.rotation.x=i<2?-1.1:1.1);z.head.rotation.x+=z.hw>7.6?-.75:0}return true}")
r("g.rotation.z=Math.sin(ph)*.035}return true;","g.rotation.z=Math.sin(ph)*.035;if(z.arm&&z.big&&mapId&&z.type==='boss'){const a=z.arms[1];if(z.dash>0){z.body.rotation.x=.42;a.rotation.x=-1.7;a.fore.rotation.x=-.1}else if(z.stag>0){z.body.rotation.x=.55;for(const q of z.arms)q.rotation.x=-.5+Math.sin(z.t*3)*.1}else if(z.cast>0){z.arms[0].rotation.x=-1;a.rotation.x=-2.7;a.fore.rotation.x=-.2}}}return true;")
r("const hidden" if False else "'The hounds are loose'","(mapId?'The wolves are hunting':'The hounds are loose')")
r("S.hounds?'Keep your back to a wall'","S.hounds?(mapId?'They circle, then leap. Watch for the one that crouches':'Keep your back to a wall')")
r("S.round===4?'Hexers curse","S.round===4&&mapId?'Seers throw frost from afar. Sidestep, or put a wall between you':S.round===4?'Hexers curse")
r("if(S.hounds)spawnZed('hound');","if(S.hounds)spawnZed(mapId?'wolf':'hound');")
r("else spawnZed(kindFor(S.round),pickWin())}","else{const k=kindFor(S.round);spawnZed(k,k==='wolf'?undefined:pickWin())}}")
r("(r<9?1:3))return'bloat';","(r<9?1:3))return'bloat';if(mapId&&r>=8&&n>.5&&n<.56&&liveOf('wolf')<3)return'wolf';")
r("S.bareRound=true;S.boss=","S.bareRound=true;S.alpha=S.round>=10?false:undefined;S.boss=")
# ================= NEW MAGIC =================
r("  // both hands\n  if(s.id==='barrage')","""  if(s.id==='spear'){shoot('spear',o,dir,50,dmg,.2,{sz:.8+s.tier*.1,pierce:3+s.tier,frz:3+s.tier*.5});const m=new T.Mesh(shardG,iceSM);m.scale.set(1.6,3.4,1.6);m.quaternion.setFromUnitVectors(UP,dir);last_().g.add(m)}
  if(s.id==='avalanche'){const v=V(f.x,0,f.z).normalize(),g=new T.Group(),m=new T.Mesh(rockG,snowBM);g.add(m);g.position.set(P.pos.x+v.x,P.fy+.6,P.pos.z+v.z);let R=.45,vy=0,x=g.position.x,z=g.position.z,fy=P.fy;const hitT=new Map(),end=2.6+s.tier*.3,ax=V(v.z,0,-v.x),max=1.7+s.tier*.25;S.shake=.15;
    fxAdd(g,end,(dt,q)=>{R=Math.min(max,R+dt*.95);const sp=9.5*dt,nx=x+v.x*sp,nz=z+v.z*sp;if(solidAt(nx+v.x*R*.5,nz+v.z*R*.5,fy)){q.t=0;return}x=nx;z=nz;const h=groundAt(x,z);if(fy-h>.3){vy-=22*dt;fy=Math.max(h,fy+vy*dt);if(fy===h){SND.boom(g.position);S.shake=Math.max(S.shake,.2);vy=0}}else{fy=h;vy=0}g.position.set(x,fy+R*.82,z);m.scale.setScalar(R*1.15);m.rotateOnWorldAxis(ax,sp/R);puff(V(x,fy+.2,z),0xdcecff,3,3,.22,.6,6,1.5);if(Math.random()<dt*14)smoke(V(x,fy+.4,z),1,0xb4c8dc,1.1,.8,.4);
      for(const e of[...zeds])if(!e.dead&&Math.abs(e.pos.y-fy)<1.8&&Math.hypot(e.pos.x-x,e.pos.z-z)<R+.55&&!(hitT.get(e)<q.t)){hitT.set(e,q.t-.6);hurt(e,dmg*(.6+R*.7),{slow:1.5});if(!e.big)e.stun=Math.max(e.stun,.7);shove(e,v,9)}},()=>blast(V(x,fy+.6,z),2+R,dmg*(.5+R*.6),d.col,{slow:2}))}
  if(s.id==='aurora'){const D=Math.max(1.5,Math.min(wd-.6,6.5)),n=Math.hypot(f.x,f.z)||1,ux=f.x/n,uz=f.z/n,cx=P.pos.x+ux*D,cz=P.pos.z+uz*D,L=3.6+s.tier*.4,m=new T.Mesh(auG,auM),y=groundAt(cx,cz),T0=7+s.tier;m.scale.set(L*2,4.2,1);m.position.set(cx,y+2.1,cz);m.rotation.y=Math.atan2(ux,uz);const g=new T.Group();g.add(m);const l=glow(d.col,6,g,.16);l.position.copy(m.position);let tk=0;
    fxAdd(g,T0,(dt,q)=>{m.scale.y=4.2*Math.min(1,(T0-q.t)*3,q.t*2+.05);tk-=dt;const go=tk<0;if(go)tk=.25;for(const e of[...zeds]){if(e.dead||Math.abs(e.pos.y-y)>2.6)continue;const a=e.pos.x-cx,b=e.pos.z-cz;if(Math.abs(a*ux+b*uz)<.95&&Math.abs(a*uz-b*ux)<L){e.slow=Math.max(e.slow,.7);if(go){hurt(e,dmg,{quiet:Math.random()<.5});puff(chest(e),pick([0x5dffb4,0x9a6bff]),4,2,.14,.4,-2)}}}
      if(Math.random()<dt*30){const a=rnd(-L,L);puff(V(cx+uz*a,y+rnd(3),cz-ux*a),pick([0x5dffb4,0x5dffb4,0x9a6bff]),1,.5,.12,.9,-1.6)}})}
  // both hands
  if(s.id==='barrage')""")
r("const shroudG=","""const snowBM=new T.MeshStandardMaterial({color:0xdfeaf5,emissive:0x35506e,emissiveIntensity:.4,roughness:.95,flatShading:true}),auG=new T.PlaneGeometry(1,1,24,1),auM=new T.ShaderMaterial({transparent:true,depthWrite:false,side:T.DoubleSide,blending:T.AdditiveBlending,uniforms:{uT,dt:{value:noiseT}},vertexShader:'varying vec2 q;uniform float uT;void main(){q=uv;vec3 p=position;p.z+=sin(uv.x*9.+uT*1.6)*.35*(.4+uv.y)+sin(uv.x*21.-uT*2.3)*.1;gl_Position=projectionMatrix*modelViewMatrix*vec4(p,1.);}',fragmentShader:'varying vec2 q;uniform float uT;uniform sampler2D dt;void main(){float r=texture2D(dt,vec2(q.x*1.7+uT*.05,uT*.09)).b,s=texture2D(dt,vec2(q.x*5.-uT*.12,q.y*.12+uT*.05)).b,a=smoothstep(.3,.75,r*.5+s*.6)*pow(1.-q.y,1.2)*smoothstep(0.,.03,q.y)*smoothstep(0.,.06,q.x)*smoothstep(1.,.94,q.x);vec3 c=mix(vec3(.15,1.9,1.),vec3(1.1,.4,2.2),smoothstep(.15,.85,q.y+r*.2-.1));gl_FragColor=vec4(c*a*1.6,1.);}'});
const shroudG=""")
r("if(s.burn){h.z.burn=s.burn;","if(s.frz&&!h.z.dead){h.z.frz=s.frz;h.z.slow=Math.max(h.z.slow,s.frz);if(!h.z.big)h.z.stun=Math.max(h.z.stun,1.3)}if(s.burn){h.z.burn=s.burn;")
r("Object.assign(SND,{\n","Object.assign(SND,{\n  spear(){hiss(5200,1600,.3,.3,3);tone(1500,420,.28,.12,'triangle')},avalanche(){hiss(260,120,1.4,.7,.6,0,'lowpass');tone(70,45,.9,.35)},aurora(){for(const[f,i]of[[392,0],[494,1],[587,2],[880,3]])setTimeout(()=>tone(f,f*1.01,1.6,.07),i*90)},\n")
# ================= FIRES AND THE BLIZZARD =================
r("const forge={type:'forge'","""// Winterhold's fires. A blizzard puts them out, and one that you relight burns for a while
const FIRE={reach:5.5,burns:15,storm:26,every:[60,85],freeze:12}; // warm radius, seconds alight in a storm, storm length, gap between storms, seconds until you freeze
const fires=fireAt.map(([x,z])=>{const y=fh[I(x,z)],p=V(mid(x),y+1.2,mid(z)),g=new T.InstancedBufferGeometry(),pl=new T.PlaneGeometry(1,1),at=[],ti=[];world=WORLDS[1];g.index=pl.index;g.attributes.position=pl.attributes.position;g.attributes.uv=pl.attributes.uv;for(const[a,b,s]of[[0,0,1.7],[.24,.12,1.15],[-.22,.16,1.2],[.02,-.26,1.1]]){at.push(p.x+a,p.y+.02+s*.28,p.z+b,s);ti.push(1,.34,.07)}g.setAttribute('at',new T.InstancedBufferAttribute(new Float32Array(at),4));g.setAttribute('tint',new T.InstancedBufferAttribute(new Float32Array(ti),3));
  const m=new T.Mesh(g,flameM);m.frustumCulled=false;world.add(m);const s=glow(0xff8a3a,3.6,null,.5);s.position.set(p.x,p.y+.5,p.z);const w=sigil(0xff8a3a,2,null,.8);w.rotation.x=-Math.PI/2;w.scale.setScalar(FIRE.reach);w.position.set(p.x,y+.05,p.z);const o={p:s.position,s,k:3.6,ph:rnd(9)};torches.push(o);const f={type:'fire',pos:V(p.x,y+1.3,p.z),y,reach:2.7,lit:true,t:0,m,s,w,o};uses.push(f);return f});world=scene;
function setFire(f,v){f.lit=v;f.t=FIRE.burns;f.m.visible=f.s.visible=v;f.o.off=!v;f.w.visible=false}fires.forEach(f=>setFire(f,true));
const warmAt=()=>fires.some(f=>f.lit&&Math.abs(f.y-P.fy)<2&&Math.hypot(f.pos.x-P.pos.x,f.pos.z-P.pos.z)<FIRE.reach);
function startStorm(t,quiet){S.storm=t;for(const f of fires)if(f.lit){setFire(f,false);smoke(f.pos,2,0x8fa2b6,1,1.6,.5)}hiss(250,1500,2.2,.5,.6);if(!quiet)banner('Blizzard','The fires are out. Light one and stay close')}
function endStorm(){S.storm=0;S.stormT=rnd(...FIRE.every);fires.forEach(f=>setFire(f,true))}
function stepStorm(dt){if(!mapId)return;const white=S.event==='white'&&S.gap<=0&&S.round>0;
  if(S.storm>0){S.storm-=dt;if(S.gap>0)S.storm=Math.min(S.storm,1.5);if(S.storm<=0){if(white)startStorm(FIRE.storm,true);else endStorm()}}else if(white)startStorm(FIRE.storm);else if(S.round>=3&&S.gap<=0&&!S.boss&&(S.stormT-=dt)<=0)startStorm(FIRE.storm);
  S.wx+=((S.storm>0?1:0)-S.wx)*Math.min(1,dt*.9);const warm=warmAt();
  for(const f of fires){f.w.visible=f.lit&&S.storm>0;if(f.w.visible){f.w.rotation.z+=dt*.2;f.w.material.opacity=Math.min(.8,f.t/5);f.t-=dt;if(f.t<=0){setFire(f,false);smoke(f.pos,3,0x8fa2b6,1,1.6,.5);hiss(3000,400,.6,.2*place(f.pos)[1])}}}
  if(has('hearth')){S.cold=0;if((S.hk=(S.hk||0)-dt)<0){S.hk=.4;for(const z of zeds)if(!z.dead&&z.state==='chase'&&z.pos.distanceTo(P.pos)<3.6){z.burn=2;z.bd=Math.max(z.bd,20+S.round*9)}}}
  else S.cold=clamp(S.cold+(S.storm>0&&!warm?100/FIRE.freeze:-45)*dt,0,100);
  if(S.cold>=100&&!S.down){S.hurtT=Math.min(S.hurtT,1);S.hp=Math.max(Math.min(S.hp,10),S.hp-9*dt);if(Math.random()<dt*2)puff(P.pos,0xdcecff,4,1,.08,.8,0)} // the cold alone never kills
  if(S.storm>0&&!warm&&S.cold>30)tip1('cold','You are freezing. Go to a fire and press Use to light it')}
const forge={type:'forge'""")
r("const usable=u=>","const usable=u=>!(u.type==='fire'&&u.lit)&&")
r("    if(u.type==='ward')a=`Hold","    if(u.type==='fire'){a=`${k}: light the fire`;c=`Keeps you warm for ${FIRE.burns} seconds`}\n    if(u.type==='ward')a=`Hold")
r("  if(u.type==='tome'&&pay(","  if(u.type==='fire'){setFire(u,true);puff(u.pos,0xff9a3a,50,4,.24,.8,-1);flash(u.pos,0xff8a3a,4);hiss(400,1800,.5,.4,.8);SND.wood(u.pos)}\n  if(u.type==='tome'&&pay(")
r("buildFlow(P.pos.x,P.pos.z);stepRound(dt);","buildFlow(P.pos.x,P.pos.z);stepRound(dt);stepStorm(dt);")
r("nr=torches.map(o=>","nr=torches.filter(o=>!o.off).map(o=>")
r("(S.event==='fog'?5:1),c=" if False else "S.event==='fog'?5:1),c=C.setHex(mode==='play'&&S.event==='blood'?0x8a0c10:M().fog);","S.event==='fog'?5:1+(mode==='play'?S.wx*4.2:0)),c=C.setHex(mode==='play'&&S.event==='blood'?0x8a0c10:mode==='play'&&S.wx>.4?0x7d95ad:M().fog);")
r("*(S.chill>0?.6:1)","*(S.chill>0?.6:S.cold>=100?.8:1)")
r("0xcfe4ff,1,.5,.07,4.5,.12,-1.1);","0xcfe4ff,1,.5,.07,4.5,.12,-1.1);\n  if(mapId&&mode==='play'&&S.wx>.05)for(let n=S.wx*dt*(isTouch?170:420);n>Math.random();n--){puff(V(c.x+rnd(4,17),c.y+rnd(-1.5,5),c.z+rnd(-13,13)),0xe6f1ff,1,1,.06,1.3,1,0);pv[pi].x-=rnd(11,17);pv[pi].z+=2}\n  if(windG)windG.gain.setTargetAtTime(mapId&&mode==='play'?.035+S.wx*.2:0,AC.currentTime,.5);")
r("let AC,master,noiseB;","let AC,master,noiseB,windG;")
r("  for(const[f,v]of[[55,.05]","  {const n=AC.createBufferSource(),b=AC.createBiquadFilter(),l=AC.createOscillator(),g=AC.createGain();n.buffer=noiseB;n.loop=true;b.type='bandpass';b.frequency.value=480;b.Q.value=1.6;l.frequency.value=.13;g.gain.value=240;l.connect(g);g.connect(b.frequency);windG=AC.createGain();windG.gain.value=0;n.connect(b);b.connect(windG);windG.connect(master);n.start();l.start()}\n  for(const[f,v]of[[55,.05]")
r("const TUNE=[[110,130.8,164.8],[98,116.5,146.8],[87.3,110,130.8],[82.4,98,123.5]];","const TUNES=[[[110,130.8,164.8],[98,116.5,146.8],[87.3,110,130.8],[82.4,98,123.5]],[[73.4,110,146.8],[87.3,130.8,174.6],[65.4,98,155.6],[77.8,116.5,146.8]]];")
r("c=TUNE[(n>>4)%4]","c=TUNES[mapId][(n>>4)%4]")
r("caul.state=0;caul.book.visible=false;","fires.forEach(f=>setFire(f,true));caul.state=0;caul.book.visible=false;")
# HUD
r('  <div id="hurt"></div>','  <div id="frost"></div><div id="hurt"></div>')
r("#hurt{position:absolute;","#frost{position:absolute;inset:0;background:radial-gradient(#0000 38%,#b9dcf699 80%,#eef8ff 118%);opacity:0}#hurt{position:absolute;")
r("Math.ceil(S.double)}`:''),r=roomIdx()","Math.ceil(S.double)}`:'')+(S.storm>0?`${S.insta>0||S.double>0?'   ':''}Blizzard ${Math.ceil(S.storm)}${S.cold>=100?'   Freezing: get to a fire':S.cold>35?'   Getting cold':''}`:''),r=roomIdx()")
r("$('hurt').style.opacity=","$('frost').style.opacity=S.cold/100;$('hurt').style.opacity=")
r("window.gravewick={","window.gravewick={fires,startStorm,setFire,icicle,here,")
r("with two maps, a boss at round 15","with two maps that play differently, a boss at round 15")
# colder creatures
r("uniform float dis,ice,hit;","uniform float dis,ice,hit,cold;")
r("totalEmissiveRadiance+=vec3(.13,.03,.022)*rm*(1.-ice)","totalEmissiveRadiance+=mix(vec3(.13,.03,.022),vec3(.05,.11,.19),cold)*rm*(1.-ice)")
r("fx={dis:{value:0},ice:{value:0},hit:{value:0}}","fx={dis:{value:0},ice:{value:0},hit:{value:0},cold:uIce}")
r("if(type==='zed')m.color.setHSL(W?rnd(.5,.65)","if(W&&dog)m.color.setRGB(.78,1.02,1.4);if(W&&type==='abbot')m.color.setRGB(.8,1,1.3);if(W&&type==='boss')m.color.setRGB(.72,1.12,1.95);if(type==='zed')m.color.setHSL(W?rnd(.54,.62)")
r("rough:.9}),q=new T.Group(),mk","rough:.9}),q=new T.Group(),_=st.color.setRGB(.8,1.12,1.6),mk")
s=s.replace("fuzz=(x,y,z)=>.014*Math.sin(x*52+y*17)*Math.sin(z*47+y*21)+.008*Math.sin(y*70+x*31)","fuzz=(x,y,z)=>.02*(vn(x*34+z*21+40,y*13-z*19+60)-.5)+.012*(vn(x*70+9,z*40+y*30+50)-.5)")
# the storm swallows the sky
r("uRed={value:0},","uRed={value:0},uWx={value:0},")
r("uniforms:{uT,m:{value:MOON},ice:uIce,red:uRed}","uniforms:{uT,m:{value:MOON},ice:uIce,red:uRed,wx:uWx}")
r("c=mix(c,dot(c,vec3(.45,.35,.2))*vec3(2.6,.22,.16),red*.85);","c=mix(c,dot(c,vec3(.45,.35,.2))*vec3(2.6,.22,.16),red*.85);\nc=mix(c,vec3(.355,.45,.555)*(.75+.35*f),wx*(1.-.35*smoothstep(.15,.9,h)));")
s=s.replace("S.wx>.4?0x7d95ad","S.wx>.4?0x5f7890").replace("vec3(.355,.45,.555)","vec3(.28,.355,.43)")
r("  if(windG)","  uWx.value=mapId&&mode==='play'?S.wx:0;\n  if(windG)")
s=s.replace("0xe6f1ff,1,1,.06,1.3,1,0)","0xe6f1ff,1,1,.1,1.3,1,0)")
r("uniform float uT,ice,red;","uniform float uT,ice,red,wx;")
# fewer draw calls: window bars and lanterns are drawn in batches
r("const m=addM(plankG[i%3],woodM,w.g);m.position.set(","const m=new T.Object3D();m.position.set(")
r("m.rotation.z=(i%2?1:-1)*rnd(.05,.2);return m});w.run=","m.rotation.z=(i%2?1:-1)*rnd(.05,.2);m.updateMatrix();return m});w.im=new T.InstancedMesh(plankG[w.x%3],woodM,5);w.pm.forEach((m,i)=>{w.im.setMatrixAt(i,m.matrix)});w.im.castShadow=w.im.receiveShadow=true;w.im.frustumCulled=false;w.g.add(w.im);w.run=")
r("const drawPlanks=w=>{w.pm.forEach((m,i)=>m.visible=i<w.planks);","const drawPlanks=w=>{w.im.count=w.planks;w.im.visible=w.planks>0;")
r("g=addM(lg,ironM,null,false);g.position.set(m.x,y,m.z);g.rotation.y=m.ry;const lx=","g=new T.Object3D();g.position.set(m.x,y,m.z);g.rotation.y=m.ry;g.updateMatrix();lan.push(g.matrix);const lx=")
r("flames.push([lx,y-.76,lz,.34,0xffb060]);torches.push({p:s.position,s,k:1.9,ph:rnd(9)})}","flames.push([lx,y-.76,lz,.34,0xffb060]);torches.push({p:s.position,s,k:1.9,ph:rnd(9)})}{const im=new T.InstancedMesh(lg,ironM,lan.length);lan.forEach((m,i)=>{im.setMatrixAt(i,m)});im.frustumCulled=false;world.add(im)}")
r("  for(const[x,z,dx,dz]of[[13,24,0,-1],[20,24,0,-1],","  const lan=[];for(const[x,z,dx,dz]of[[13,24,0,-1],[20,24,0,-1],")
