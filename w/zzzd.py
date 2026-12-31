# Lighter crowds: shadows are cast from simpler bodies, and only the nearest few are drawn in full detail
r("l=cd<Q.lod?0:cd<Q.lod+5?1:2;","l=cd<Q.lod&&(z.big||z.fine||zeds.length<5)?0:cd<Q.lod+5?1:2;")
r("function tick(dt){","""const fineN=[];let fineT=0;
// the nearest four get every wrinkle; behind them the difference cannot be seen
function pickFine(dt){if((fineT-=dt)>0)return;fineT=.2;fineN.length=0;for(const z of zeds){z.fd=z.pos.distanceToSquared(cam.position)*(z.fine?.8:1);if(!z.dead)fineN.push(z)}fineN.sort((a,b)=>a.fd-b.fd);const n=eco>2?3:4;for(let i=0;i<fineN.length;i++)fineN[i].fine=i<n}
{const f=R.shadowMap.render;R.shadowMap.render=function(l,sc,c){if(!l.length||!R.shadowMap.needsUpdate&&!R.shadowMap.autoUpdate)return f.call(this,l,sc,c);const o=[];for(const z of zeds)for(const m of z.parts){const g=m.userData.g;if(g&&g[2]&&m.geometry!==g[2]){const s=m.geometry===g[0]?g[1]:g[2];o.push(m,m.geometry);m.geometry=s}}f.call(this,l,sc,c);for(let i=0;i<o.length;i+=2)o[i].geometry=o[i+1]}}
function tick(dt){pickFine(dt);""")
# grain is projected three ways at once: it does not need the longest filter
r("t.anisotropy=8;if(srgb)t.encoding","t.anisotropy=n<=512&&!srgb?4:8;if(srgb)t.encoding")
