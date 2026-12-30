# ---- FOUND BY THE AUDIT: damaged saves, a blocked download, a lost picture, thin sliders, old wording ----
# a saved run is checked and mended piece by piece before it is offered, so a damaged one can never stop the game
span("const goodRun=r=>r&&r.s","const boot=d=>{","""const goodRun=r=>{try{const s=r&&r.s,num=(v,d,a,b)=>typeof v==='number'&&Number.isFinite(v)?clamp(Math.floor(v),a,b):d,own=(o,k)=>typeof k==='string'&&Object.prototype.hasOwnProperty.call(o,k),only=(l,o)=>Array.isArray(l)?[...new Set(l)].filter(k=>own(o,k)):[];
  if(!s||typeof s!=='object'||!(num(s.round,0,0,999)>0)||!Array.isArray(s.slots)||!Array.isArray(r.doors)||!Array.isArray(s.perks))return false;
  s.round=num(s.round,1,1,999);s.staff=num(s.staff,0,0,STAFF.length-1);const had=new Set();s.slots=s.slots.filter(q=>q&&own(SPELLS,q.id)&&!had.has(q.id)&&had.add(q.id)).slice(0,STAFF[s.staff].slots).map(q=>({id:q.id,tier:num(q.tier,0,0,3)}));if(!s.slots.length)return false;
  s.cur=num(s.cur,0,0,s.slots.length-1);s.perks=only(s.perks,PERKS);s.relics=only(s.relics,RELICS);for(const k of['ess','earned','kills','crits','bonus','sarc','ropeR','skulls','relR'])s[k]=num(s[k],0,0,1e9);s.runes=num(s.runes,2,0,4);for(const k of['q','qn','furn'])if(k in s&&num(s[k],null,0,1e9)===null)delete s[k];s.hor=!!s.hor;s.won=!!s.won;s.tr=s.tr&&typeof s.tr==='object'?{melee:num(s.tr.melee,0,0,1e9),bolt:!!s.tr.bolt}:{melee:0,bolt:false};
  r.map=num(r.map,0,0,MAPS.length-1);r.doors=[...new Set(r.doors)].filter(i=>Number.isInteger(i)&&doors[i]);r.lit=skulls.map((k,i)=>Array.isArray(r.lit)&&!!r.lit[i]);return true}catch{return false}};
""")
# say what went wrong at the start, and on the web page use the copy of the library that sits beside it
r("""<script src="https://cdnjs.cloudflare.com/ajax/libs/three.js/r128/three.min.js"></script>""","""<script src="https://cdnjs.cloudflare.com/ajax/libs/three.js/r128/three.min.js"></script><script>window.THREE||/github\\.io$/.test(location.hostname)&&document.write('<script src="three.min.js"><\\/script>')</script>""")
r("textContent='Could not start: this browser may not support 3D'","textContent=window.THREE?'Could not start: this browser may not support 3D':'Could not load. Check your connection and reload'")
# if the device takes the picture away, wait for the player instead of playing on in the dark
r("addEventListener('blur',()=>{for(const k in keys)","canvas.addEventListener('webglcontextlost',()=>{if(mode==='play'&&!S.down)pause()});addEventListener('blur',()=>{for(const k in keys)")
# sliders a thumb can catch
r("input[type=range]{width:100%;","input[type=range]{width:100%;height:36px;margin:0;")
# the crucible counts too, and there are three maps
r("Take a legendary spell from the cauldron or the well","Take a legendary spell from the cauldron, the well or the crucible")
r("with two maps that play differently and have their own spells, enemies and hazards, a boss at round 15 and optional challenges.","with three maps that play differently and have their own spells, enemies and hazards, a boss at round 15, a one-on-one boss arena and optional challenges.")
