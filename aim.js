const open=require('./lib').open;const t=process.argv[2]==='touch';(async()=>{const{b,p}=await open(t?{hasTouch:true,isMobile:true,viewport:{width:844,height:390}}:{});
console.log('aim',process.argv[2],JSON.stringify(await p.evaluate(()=>{window.__test=1;window.__sim=1;const g=gravewick,o={};g.setQuality('low');
const trial=(type,on,yaw,pitch,cast=true)=>{g.start();g.S.gap=1e9;g.S.freeCast=1e9;g.S.safe=1e9;document.getElementById('assist').checked=on;const z=g.spawnZed(type,g.wins[0]);z.state='chase';z.speed=.01;z.pos.set(33,0,34);z.hp=z.max=1e6;g.tick(1/30);const h=z.scale*(type==='hound'?.6:1.2);g.P.yaw=yaw;g.P.pitch=Math.atan2(h-1.65,8)+pitch;g.casting=cast;for(let i=0;i<60;i++)g.tick(1/30);g.casting=false;return[Math.round(1e6-z.hp),+g.P.yaw.toFixed(2),+g.P.pitch.toFixed(2)]};
for(const type of['hound','zed'])for(const on of[true,false])o[type+on]=trial(type,on,.15,.15);
o.farOff=trial('zed',true,.6,0);o.notCasting=trial('zed',true,.15,0,false);
// head aim should survive
g.start();o.head=(()=>{const a=trial('zed',true,0,Math.atan2(1.82-1.65,8)-Math.atan2(1.2-1.65,8));return a})();return o})));await b.close()})();
