const open=require('./lib').open;(async()=>{const{b,p}=await open();console.log('leak',JSON.stringify(await p.evaluate(()=>{window.__test=1;const g=gravewick;g.setQuality('low');g.start();g.S.gap=1e9;const m=()=>({...g.info.memory}),r=[];g.tick(.03);r.push(m());
 for(let k=0;k<2;k++){for(let i=0;i<15;i++){g.dropItem({x:33,z:38},'mana');g.learn('rift');g.S.cd=0;g.cast();for(let j=0;j<3;j++)g.tick(.03)}window.__sim=1;for(let i=0;i<900;i++)g.tick(1/30);window.__sim=0;g.tick(.03);r.push(m())}
 return r})));await b.close()})();
