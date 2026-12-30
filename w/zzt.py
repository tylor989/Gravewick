# ---- BETTER CHAIN LIGHTNING, MORE SETTINGS, A LIGHTER ABBEY, A PROPER SHARED LINK ----
# chain lightning was slower than the cheaper soul swarm: it hits harder and costs less mana
r("col:0xfff27a,mana:13,rate:.45,dmg:120,cost:1000","col:0xfff27a,mana:11,rate:.45,dmg:158,cost:1000")

# ---- settings: field of view, inverted look, and any key can be changed ----
r("""<label for="assist" id="assistrow">""","""<label for="fov">Field of view<input id="fov" type="range" min="60" max="95" value="74"></label>
    <label for="inv">Invert look<input id="inv" type="checkbox"></label>
    <label for="assist" id="assistrow">""")
r("""  <p id="riddle" hidden></p>""","""  <div id="bindbox"><button id="bindb" class="quiet" aria-expanded="false" aria-controls="binds">Change keys</button><div id="binds" hidden></div></div>
  <p id="riddle" hidden></p>""")
r(".opts label{display:grid;",""".mapping #bindbox,.touching #bindbox{display:none}#bindbox{width:100%;margin:0 0 20px}#binds{display:grid;grid-template-columns:repeat(auto-fill,minmax(230px,1fr));gap:8px 26px;margin-top:14px;max-width:760px}#binds[hidden]{display:none}#binds label{display:grid;grid-template-columns:1fr 112px;align-items:center;gap:10px;font-size:17px}#binds button{min-height:40px;padding:0 8px;font-size:16px}#binds button.wait{background:var(--wisp);color:#0a0406}#binds p{grid-column:1/-1;margin:4px 0 0;min-height:1.4em}
.opts label{display:grid;""")
r("P.pitch=clamp(P.pitch-dy*k*sens(),-1.45,1.45)};","P.pitch=clamp(P.pitch-dy*k*sens()*($('inv').checked?-1:1),-1.45,1.45)};")
r("cam.fov=w<h?88:74;","cam.fov=eye(w,h);")
r("function size(){\n","const eye=(w,h)=>w<h?clamp(+$('fov').value+14,74,100):+$('fov').value;\nfunction size(){\n")
r("if(opt.bri)$('bri').value=opt.bri;","if(opt.bri)$('bri').value=opt.bri;if(opt.fov>0)$('fov').value=opt.fov;$('inv').checked=opt.inv===true;")
r("gfx:$('gfx').value,assist:$('assist').checked});","gfx:$('gfx').value,assist:$('assist').checked,fov:+$('fov').value,inv:$('inv').checked});{const f=eye(innerWidth||800,innerHeight||600);if(cam.fov!==f){cam.fov=f;cam.updateProjectionMatrix()}}")
r("for(const i of['sens','vol','mus','bri','gfx','assist'])","for(const i of['sens','vol','mus','bri','gfx','assist','fov','inv'])")
# the game always thinks in the usual keys; a changed key is translated as it arrives
r("const keys={};let touch=","""const BINDS={KeyW:'Forward',KeyS:'Back',KeyA:'Left',KeyD:'Right',ShiftLeft:'Run',KeyE:'Buy, open, mend',Space:'Blink',KeyR:'Refill mana',KeyF:'Staff strike',KeyG:'Rune bomb',KeyC:'Left-hand spell',KeyQ:'Swap spells',KeyM:'Map',KeyP:'Pause'},bound={},BKEY=/^(Key[A-Z]|Digit\\d|Numpad\\w+|Arrow\\w+|F[1-9]|Space|Tab|CapsLock|Enter|Backspace|(Shift|Control|Alt)(Left|Right)|Backquote|Minus|Equal|Bracket(Left|Right)|Backslash|Semicolon|Quote|Comma|Period|Slash|IntlBackslash)$/;
{const s=store.get('keys',null);for(const a in BINDS)bound[a]=a;if(s&&typeof s==='object'){const n=Object.keys(BINDS).map(a=>typeof s[a]==='string'&&BKEY.test(s[a])?s[a]:a);if(new Set(n).size===n.length)Object.keys(BINDS).forEach((a,i)=>bound[a]=n[i])}}
const keyOf=c=>{for(const a in bound)if(bound[a]===c)return a;return c in BINDS||c==='ShiftRight'&&bound.ShiftLeft!=='ShiftLeft'?'':c};
const keyName=a=>{const c=bound[a]||a;return c.replace(/^(Key|Digit)/,'').replace(/^Numpad/,'Num ').replace(/^Arrow(\\w+)/,'$1 arrow').replace(/^(Shift|Control|Alt)(Left|Right)$/,(m,k,s)=>c==='ShiftLeft'&&a==='ShiftLeft'?'Shift':`${s} ${k==='Control'?'Ctrl':k}`).replace('Backquote','`').replace('Minus','-').replace('Equal','=').replace('BracketLeft','[').replace('BracketRight',']').replace('IntlBackslash','\\\\').replace('Backslash','\\\\').replace('Semicolon',';').replace('Quote',"'").replace('Comma',',').replace('Period','.').replace('Slash','/').replace('CapsLock','Caps')};
const keys={};let touch=""")
r("addEventListener('keydown',e=>{if(mode!=='play'){if(mode==='pause'&&(e.code==='KeyP'||e.code==='KeyM'&&!$('mapbox').hidden))resume();else if(mode==='pause'&&e.code==='KeyM')mapView(true);","addEventListener('keydown',e=>{const c=keyOf(e.code);if(mode!=='play'){if(mode==='pause'&&!e.repeat&&(c==='KeyP'||c==='KeyM'&&!$('mapbox').hidden))resume();else if(mode==='pause'&&!e.repeat&&c==='KeyM')mapView(true);")
r("pickRelic(S.offer[e.code[5]-1]||S.offer[0]);return}const c=e.code;if(['Space','ArrowUp','ArrowDown','ArrowLeft','ArrowRight','Tab'].includes(c))e.preventDefault();if(e.repeat)return;keys[c]=true;","pickRelic(S.offer[e.code[5]-1]||S.offer[0]);return}if(['Space','ArrowUp','ArrowDown','ArrowLeft','ArrowRight','Tab'].includes(e.code)||bound[c]===e.code&&!e.metaKey&&!/^Key[A-Z]$/.test(e.code)||/^(Quote|Slash|Backspace|Alt)/.test(e.code)&&bound[c]===e.code)e.preventDefault();if(e.repeat||!c)return;keys[c]=true;")
r("addEventListener('keyup',e=>keys[e.code]=false);","addEventListener('keyup',e=>{keys[keyOf(e.code)]=false;if(e.code==='ShiftRight')keys.ShiftRight=false});")
r("&&!/^(Escape|KeyP)$/.test(e.code))struggle()","&&!/^(Escape|KeyP)$/.test(keyOf(e.code)))struggle()")
# every hint names the key you chose
r("padOn?padName(2):touch?'Use':'E'","padOn?padName(2):touch?'Use':keyName('KeyE')")
r("'Tap Strike':'Press F'}","'Tap Strike':'Press '+keyName('KeyF')}")
r("btn('R','Mana',4)","btn(keyName('KeyR'),'Mana',4)",2)
r("btn('G','Rune',5)","btn(keyName('KeyG'),'Rune',5)");r("btn('Space','Blink',0)","btn(keyName('Space'),'Blink',0)")
r("[['WASD','move, Shift to run']","[[['KeyW','KeyA','KeyS','KeyD'].map(keyName).join(['KeyW','KeyA','KeyS','KeyD'].every(k=>keyName(k).length<2)?'':', '),`move, ${keyName('ShiftLeft')} to run`]")
r("['E','buy, open, hold to mend'],['Space','blink out of trouble'],['R','hold to refill mana'],['Q','swap spells'],['G','throw a rune bomb'],['F','strike, or turn a blow aside'],['M','map']","[keyName('KeyE'),'buy, open, hold to mend'],[keyName('Space'),'blink out of trouble'],[keyName('KeyR'),'hold to refill mana'],[keyName('KeyQ'),'swap spells'],[keyName('KeyG'),'throw a rune bomb'],[keyName('KeyF'),'strike, or turn a blow aside'],[keyName('KeyM'),'map'],['Pause menu','change keys, view and look']")
r("join('');drawKeys();","""join('');drawKeys();
// the list of keys on the pause screen: press one, then the key you want. A key already in use swaps places
{let wait=null,eat='';const box=$('binds'),done=t=>{wait=null;draw();$('bindsay').textContent=t||''},save=()=>{store.set('keys',bound);drawKeys();if(S)hud()};
  const draw=()=>{box.innerHTML=Object.keys(BINDS).map(a=>`<label><span>${BINDS[a]}</span><button class="quiet" data-a="${a}" aria-label="${BINDS[a]}, ${keyName(a).replace(/"/g,'')}"></button></label>`).join('')+'<p id="bindsay" role="status"></p><button class="quiet" id="bindr">Usual keys</button>';box.querySelectorAll('[data-a]').forEach(b=>{b.textContent=keyName(b.dataset.a);b.onclick=()=>{if(wait)done();const n=box.querySelector(`[data-a=${b.dataset.a}]`);wait=b.dataset.a;n.textContent='Press a key';n.className='wait';n.focus();$('bindsay').textContent=`Press a key for ${BINDS[wait].toLowerCase()}, or Escape to keep it`}});$('bindr').onclick=()=>{for(const a in BINDS)bound[a]=a;save();done('Back to the usual keys')}};
  $('bindb').onclick=()=>{const o=box.hidden;box.hidden=!o;$('bindb').setAttribute('aria-expanded',o);wait=null;if(o)draw()};
  addEventListener('keydown',e=>{if(!wait)return;e.preventDefault();e.stopImmediatePropagation();if(e.repeat)return;eat=e.code;const a=wait;if(e.code==='Escape')done();else if(!BKEY.test(e.code)){$('bindsay').textContent='That key cannot be used. Try another';return}else{const o=Object.keys(bound).find(k=>bound[k]===e.code&&k!==a);let t='';if(o){bound[o]=bound[a];t=`${BINDS[o]} is now ${keyName(o)}`}bound[a]=e.code;if(o)t=`${BINDS[o]} is now ${keyName(o)}`;save();done(t)}box.querySelector(`[data-a=${a}]`).focus()},true);
  addEventListener('keyup',e=>{if(eat===e.code){eat='';e.preventDefault();e.stopImmediatePropagation()}},true);
  addEventListener('pointerdown',e=>{if(wait&&!box.contains(e.target))done()},true)}""")

# ---- a lighter abbey: a carved stone is drawn in full only when you are near it and facing it ----
r("const g=sculpt(k<5?fs[k]:thr,...bb[k],[.0125,.0125,.0125,.0165,.04,.027][k]*(isTouch?1.5:1));","const st=[.0125,.0125,.0125,.0165,.04,.027][k]*(isTouch?1.5:1),g=sculpt(k<5?fs[k]:thr,...bb[k],st),far=k===4?null:sculpt(k<5?fs[k]:thr,...bb[k],st*(isTouch?1.6:2.1),0,.002);")
r("inst(g,k<5?m:tm,l.filter(q=>q[1]===w).map(q=>q[2]))}","const at=l.filter(q=>q[1]===w).map(q=>q[2]),n=inst(g,k<5?m:tm,at);if(far){const f=inst(far,k<5?m:tm,at);nearFar.push({w,n,f,at,m:n.instanceMatrix.array.slice(),c:n.instanceColor&&n.instanceColor.array.slice(),k:''})}}")
r("const saints=[],gibbets=[];","""function stepStones(){const s=Math.sin(cam.rotation.y),c=Math.cos(cam.rotation.y),x=cam.position.x,z=cam.position.z;for(const o of nearFar){if(!o.w.visible)continue;let k='';for(const q of o.at){const a=q[0]-x,b=q[2]-z,d=Math.hypot(a,b);k+=d<3||d<(o.at.length>1?11:20)&&-a*s-b*c>-.5?1:0}if(k===o.k)continue;o.k=k;for(const[im,v]of[[o.n,'1'],[o.f,'0']]){let j=0;for(let i=0;i<k.length;i++)if(k[i]===v){im.instanceMatrix.array.set(o.m.subarray(i*16,i*16+16),j*16);if(o.c)im.instanceColor.array.set(o.c.subarray(i*3,i*3+3),j*3);j++}im.count=j;im.visible=j>0;im.instanceMatrix.needsUpdate=true;if(o.c)im.instanceColor.needsUpdate=true}}}
const saints=[],gibbets=[];""")
r("const liesOn=[];","const liesOn=[],nearFar=[];")
r("  if(window.__sim)return;pMat.uniforms","  if(window.__sim)return;stepStones();pMat.uniforms")

# ---- a picture and a few words when the link is shared ----
r('<meta name="viewport"','''<meta name="description" content="A free first-person wave survival game in your browser. You are the last wizard inside, and the dead are at the windows.">
<meta property="og:type" content="website"><meta property="og:site_name" content="Gravewick"><meta property="og:title" content="Gravewick"><meta property="og:description" content="You are the last wizard inside, and the dead are at the windows. Free to play in your browser, on a phone or a computer."><meta property="og:url" content="https://tylor989.github.io/Gravewick/"><meta property="og:image" content="https://tylor989.github.io/Gravewick/preview.jpg"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta property="og:image:alt" content="The dead walking up the nave of a ruined abbey under a blood moon"><meta name="twitter:card" content="summary_large_image">
<meta name="viewport"''')
# the largest pieces of scenery are cut into squares that share one set of points, so what is behind you is not drawn
r("setTimeout(finish,60);","""for(const w of WORLDS)for(const m of[...w.children]){const g=m.geometry;if(!m.isMesh||m.isInstancedMesh||m.children.length||Array.isArray(m.material)||m.material.transparent||!m.frustumCulled||m.morphTargetInfluences)continue;const p=g.attributes.position,ix=g.index,n=(ix?ix.count:p.count)/3;if(n<30000||g.drawRange.count!==Infinity)continue;
  g.computeBoundingBox();const b=g.boundingBox,A=Math.max(1,Math.round((b.max.x-b.min.x)/24)),B=Math.max(1,Math.round((b.max.z-b.min.z)/24)),cut=Array.from({length:A*B},()=>[]);if(A*B<2)continue;
  for(let i=0;i<n;i++){const a=ix?ix.getX(i*3):i*3,c=ix?ix.getX(i*3+1):i*3+1,d=ix?ix.getX(i*3+2):i*3+2,u=clamp((p.getX(a)-b.min.x)/(b.max.x-b.min.x)*A|0,0,A-1),v=clamp((p.getZ(a)-b.min.z)/(b.max.z-b.min.z)*B|0,0,B-1);cut[u*B+v].push(a,c,d)}
  for(const l of cut)if(l.length){const q=new T.BufferGeometry(),box=new T.Box3(),e=V();for(const k in g.attributes)q.setAttribute(k,g.attributes[k]);q.setIndex(new T.BufferAttribute(new Uint32Array(l),1));for(const i of l)box.expandByPoint(e.fromBufferAttribute(p,i));q.boundingSphere=box.getBoundingSphere(new T.Sphere());q.boundingBox=box;const o=new T.Mesh(q,m.material);o.castShadow=m.castShadow;o.receiveShadow=m.receiveShadow;o.renderOrder=m.renderOrder;m.add(o)}g.setDrawRange(0,0)}
setTimeout(finish,60);""")
# the way back to the fight stays at the top, whatever is listed below it
r("#binds{display:grid;","#pause:not(.mapping)>h2{order:-2}#pause:not(.mapping)>.row{order:-1;margin-bottom:6px}#binds{display:grid;")
