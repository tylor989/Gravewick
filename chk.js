const open=require('./lib').open;(async()=>{const{b,p}=await open({hasTouch:true,isMobile:true,viewport:{width:844,height:390}});
console.log('chk',JSON.stringify(await p.evaluate(()=>{window.__test=1;window.__sim=1;const g=gravewick,o={};g.setQuality('low');
g.start({s:{round:4,ess:9,earned:9,kills:1,crits:0,slots:[{id:'bolt',tier:0}],cur:0,staff:0,perks:[],runes:2,skulls:2},lit:[true,false,true,false,false],doors:[0]});o.lit=g.skulls.map(k=>k.lit);o.n=g.S.skulls;
g.start({s:{round:4,ess:9,earned:9,kills:1,crits:0,slots:[{id:'bolt',tier:0}],cur:0,staff:0,perks:[],runes:2},doors:[0]});o.oldSave=[g.S.round,g.S.skulls,g.skulls.map(k=>k.lit)];
g.S.slots=[{id:'barrage',tier:0},{id:'ember',tier:0},{id:'storm',tier:0}];g.S.staff=2;g.swap(1);
const hud=document.querySelector('.br').getBoundingClientRect(),B=[...document.querySelectorAll('#touch button')].filter(e=>e.offsetParent).map(e=>[e.textContent,e.getBoundingClientRect()]);o.hudBottom=hud.bottom;
o.overlaps=B.flatMap(([a,x],i)=>[...B.slice(i+1),['HUD',hud]].filter(([,y])=>x.left<y.right&&y.left<x.right&&x.top<y.bottom&&y.top<x.bottom).map(([c])=>a+'/'+c));return o})));
await p.touchscreen.tap(844-262-31,390-112-31);console.log('strike tap works',await p.evaluate(()=>gravewick.S.melee>0));await b.close()})();
