// is everything where it can be used? every machine, book and table against doors, windows, props and each other. node place.js [game.html]
const fs=require('fs'),r0=fs.readFileSync,F=process.argv[2];if(F)fs.readFileSync=(f,...a)=>r0(/index\.html$/.test(f)?F:f,...a);const open=require('./lib').open;
(async()=>{const{b,p}=await open({viewport:{width:200,height:100}});const r=await p.evaluate(()=>{window.__test=1;window.__sim=1;window.requestAnimationFrame=()=>0;const g=gravewick,W=g.GW,out=[],cell=v=>Math.floor(v/2),K=(x,z)=>g.kind[z*W+x],mp=x=>x<96?0:x<168?1:2,X0=[0,48,84],nm=u=>u.type+(u.id?':'+u.id:'')+'@'+(u.pos.x/2-X0[mp(u.pos.x)]).toFixed(1)+','+(u.pos.z/2).toFixed(1);
const U=g.uses.filter(u=>u.type!=='door'&&u.type!=='ward'&&u.pos.x>0&&u.pos.x<236),say=(u,s)=>out.push(mp(u.pos.x)+' '+nm(u)+' '+s);
const box=(u,x,z)=>Math.hypot(Math.max(x*2-u.pos.x,0,u.pos.x-x*2-2),Math.max(z*2-u.pos.z,0,u.pos.z-z*2-2));
for(const u of U){const cx=cell(u.pos.x),cz=cell(u.pos.z);
for(const d of g.doors)for(const k of[0,1]){const q=box(u,d.x+d.ax*k,d.z+d.az*k);if(q<.9){say(u,'in the doorway '+(d.x-X0[d.m])+','+d.z+' ('+q.toFixed(1)+' m)');break}}
for(const w of g.wins||[])if(box(u,w.x,w.z)<.5)say(u,'on a window');
for(const o of U)if(o!==u&&o.id!==u.id&&Math.hypot(o.pos.x-u.pos.x,o.pos.z-u.pos.z)<1.9&&U.indexOf(o)>U.indexOf(u))say(u,'on top of '+nm(o));
if(u.type==='perk'||u.type==='tome')for(const p of g.props)if(p.t!=='mausoleum'&&box(u,p.x,p.z)<.8)say(u,'behind '+p.t+' '+(p.x-X0[mp(p.x*2)])+','+p.z)}
return{types:[...new Set(U.map(u=>u.type))],hasProps:!!g.props,hasWins:!!g.wins,out,m2:U.filter(u=>mp(u.pos.x)===2).map(nm)}});console.log(JSON.stringify({t:r.types,p:r.hasProps,w:r.hasWins}));console.log(r.m2.join(' '));console.log(r.out.join('\n'));console.log('place',r.out.length?'WRONG':'ok');await b.close();process.exit(r.out.length?1:0)})().catch(e=>{console.log('FAIL',e.message.slice(0,400));process.exit(1)})
