# ================= NOTHING TWICE =================
# scares, writing on the walls and sounds in the dark are dealt like cards, not rolled like dice, and the game remembers between runs what you have seen
r("const store={get(","const dealt={};function deal(n,keys,keep){const M=dealt[n]=dealt[n]||keep&&store.get('dk.'+n,0)||{},l=[...keys].map(k=>[M[k]||0,Math.random(),k]).sort((a,b)=>a[0]-b[0]||a[1]-b[1]),h=Math.ceil(l.length/2),due=Math.max(0,...Object.values(M))-l.length*1.4,a=l.slice(0,h).sort((a,b)=>(b[0]<due)-(a[0]<due)||a[1]-b[1]);return[...a,...l.slice(h)].map(e=>e[2])}\nfunction drawn(n,k,keep){const M=dealt[n];M[k]=Math.max(0,...Object.values(M))+1;if(keep)store.set('dk.'+n,M);return k}\nconst store={get(")
r("for(let i=0;i<4;i++){const k=pick(l);if(SCARES[k]()){S.drL=k;break}}S.dr=rnd(24,44)}","for(const k of deal('sc',l,1).slice(0,7))if(SCARES[k]()){S.drL=drawn('sc',k,1);break}S.dr=rnd(24,44)}")
r("let k;do k=Math.random()*SAYS.length|0;while(k===wall.n);wall.n=k;scrawl(SAYS[k]);","const k=drawn('says',deal('says',SAYS.keys(),1)[0],1);wall.n=k;scrawl(SAYS[k]);")
r("play(...pick([['whisper',{...o,v:.16}]","play(...((L=>L[drawn('odd',deal('odd',L.keys())[0])])([['whisper',{...o,v:.16}]")
r("['croak',{...o,v:.2,rate:.8}]]))}}","['croak',{...o,v:.2,rate:.8}]])))}}")
r("window.gravewick={","window.gravewick={deal,drawn,dealt,")
# ================= OMENS =================
# the same dead, met another way: on the third round, the ninth, and every third after that
r("  ley:{name:'Ley Storm',","  march:{omen:1,name:'The Procession',say:'One window, one line. Each one you fell quickens the rest'},\n  graves:{omen:1,name:'Shallow Graves',say:'Nothing at the windows tonight. Watch the floor'},\n  still:{omen:1,name:'Dead Silence',say:'You will not hear them. Keep turning. They pay half again'},\n  ley:{name:'Ley Storm',")
r("const eventFor=r=>r===7?","const OMENS=Object.keys(EVENTS).filter(k=>EVENTS[k].omen),omenAt=r=>r===3||r>=9&&r%3===0&&r%5>0;\nconst eventFor=r=>omenAt(r)?drawn('omen',deal('omen',OMENS,1)[0],1):r===7?")
r("filter(k=>k!==S.lastEvent&&k!==(mapId?'fog':'white'))","filter(k=>!EVENTS[k].omen&&k!==S.lastEvent&&k!==(mapId?'fog':'white'))")
# one window, a bell and a light over it
r("function pickWin(){const op=","function pickWin(){if(S.event==='march'&&S.omW)return S.omW;const op=")
r("const digs=w=>ghosting?false:","const digs=w=>ghosting||S.event==='march'?false:S.event==='graves'?true:")
r("Math.random()<dusk()*.75&&riseNear(z))","(S.event==='graves'||S.event!=='march'&&Math.random()<dusk()*.75)&&riseNear(z))")
r("if(d>4.5&&d<11&&!inSight(x,y)&&","if(d>(S.event==='graves'?5.5:4.5)&&d<11&&(S.event==='graves'||!inSight(x,y))&&")
r("else{const k=kindFor(S.round);spawnZed(","else if(S.event==='march'){S.spawnT=rnd(1.15,1.4)*(S.hor?1.5:1);const z=spawnZed('zed',S.omW);z.speed=1.45*(S.omK||1);z.stalk=false;z.eye.visible=true}else{const k=EVENTS[S.event]?.omen?'zed':kindFor(S.round);spawnZed(")
r("function unjam(dt){","""function stepOmen(dt){const on=S.event==='march'&&S.gap<=0&&!S.down;if(!on){if(omG.visible)omG.visible=false;return}
  if(!S.omW){S.omK=1;S.omW=pickWin();S.omT=.6;S.omN=S.kills;const w=S.omW;omG.position.set(w.pos.x-w.dx*.35,w.pos.y+.35,w.pos.z-w.dz*.35)}
  omG.visible=true;omG.scale.setScalar(S.hor?6:3.4);omG.material.opacity=(S.hor?1:.6)*(.8+.2*Math.sin(S.time*9)*Math.sin(S.time*5.3));
  if(S.kills>S.omN){const n=S.kills-S.omN;S.omN=S.kills;S.omK=Math.min(2.6,S.omK*Math.pow(1.055,n));for(const z of zeds)if(!z.dead&&z.type==='zed'&&!z.crawl)z.speed=Math.min(4.6,Math.max(z.speed,1.45*S.omK))}
  if((S.omT-=dt)<0){S.omT=4.2/S.omK;play('bell',{p:{x:S.omW.pos.x,z:S.omW.pos.z},v:.55,rate:.62,wet:.8,gap:0})}}
const omG=glow(0xff7a2a,3.4,scene,.6);omG.visible=false;
function unjam(dt){""")
r("  unjam(dt);\n","  unjam(dt);stepOmen(dt);\n")
r("S.event=eventFor(S.round);","S.event=eventFor(S.round);S.omW=null;")
# not a sound out of them
r("function play(n,o={}){\n","const HUSH=new Set(['groan','screech','growl','snarl','drag','croak','sob','whisper','dirt','creak','roar']);\nfunction play(n,o={}){\n  if(S&&S.event==='still'&&HUSH.has(n)&&mode==='play'&&!S.grab&&S.gap<=0)return;\n")
r("if(S.event==='blood')n*=2;","if(S.event==='blood')n*=2;else if(S.event==='still')n=Math.round(n*.15)*10;")
r("step(z){const big=z.big","step(z){if(S.event==='still'&&!z.big)return;const big=z.big")
r("n=Math.round(n*.15)*10;","n=Math.round(n*.3)*5;")
r("window.gravewick={","window.gravewick={get omG(){return omG},")
r("omG.visible=false;\nfunction unjam","omG.visible=false;omG.material.color.multiplyScalar(2.6);\nfunction unjam")
r("  if(S.kills>S.omN){const n=","  if((S.omF=(S.omF||0)-dt)<0){S.omF=.07;const w=S.omW,k=rnd(-.85,.85),s=Math.random()<.5;puff(V(w.pos.x-w.dx*.42+(w.dz?(s?k:Math.sign(k)*.9):0),w.pos.y+(s?-.5:rnd(-.5,1)),w.pos.z-w.dz*.42+(w.dx?(s?k:Math.sign(k)*.9):0)),pick([0xff7a2a,0xffa040,0xe8480e]),1,.25,S.hor?.7:.5,.6,-2.2)}\n  if(S.kills>S.omN){const n=")
