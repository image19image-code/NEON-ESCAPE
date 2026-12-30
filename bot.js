// Plays through the game's real keyboard handlers. Reads state, never writes it.
window.bot=()=>{const held=new Set();const key=(t,c)=>window.dispatchEvent(new KeyboardEvent(t,{code:c,bubbles:true}));
 window.S={runs:[],types:{},shield:0,frames:[],maxE:0,maxP:0};let last=performance.now(),was=true,w=0;
 const tick=t=>{requestAnimationFrame(tick);S.frames.push(t-last);last=t;if(window.STOP){held.forEach(c=>key('keyup',c));held.clear();if(!T('running')&&was){S.runs.push({...w});was=false}return}
  const s=T('({running,paused,player,enemies,gems,orb,W,H,elapsed,level,score,shield,dashCooldown,p:particles.length,g:run.gems})');
  if(!s.running){if(was){S.runs.push({...w});was=false;held.forEach(c=>key('keyup',c));held.clear();setTimeout(()=>document.querySelector('#startBtn').click(),700)}return}
  was=true;w={secs:Math.round(s.elapsed),level:s.level,score:Math.floor(s.score),crystals:s.g};
  S.maxE=Math.max(S.maxE,s.enemies.length);S.maxP=Math.max(S.maxP,s.p);if(s.shield>0)S.shield++;
  for(const e of s.enemies)if(e.type)S.types[e.type]=1;
  let best,bs=-1e9,near=1e9;for(const e of s.enemies)near=Math.min(near,Math.hypot(e.x-s.player.x,e.y-s.player.y)-e.r);
  for(let i=0;i<17;i++){const a=i/16*Math.PI*2,dx=i<16?Math.cos(a):0,dy=i<16?Math.sin(a):0;let v=0;
   for(const h of [.2,.45,.8]){const x=Math.max(14,Math.min(s.W-14,s.player.x+dx*265*h)),y=Math.max(14,Math.min(s.H-14,s.player.y+dy*265*h));
    for(const e of s.enemies){const d=Math.hypot(e.x-x,e.y-y),m=Math.hypot(e.x-s.player.x,e.y-s.player.y)||1,z=Math.max(5,d-e.r-13+(e.speed||80)*h*-.6*(m>d?1:.3));v-=900/(z*z)/h**.3}
    v-=60/Math.max(20,Math.min(x,s.W-x))+60/Math.max(20,Math.min(y,s.H-y))}
   const goal=s.orb||s.gems[0];if(goal)v-=Math.hypot(goal.x-s.player.x-dx*120,goal.y-s.player.y-dy*120)/900;
   if(v>bs){bs=v;best=[dx,dy]}}
  const want=new Set();if(best[0]>.38)want.add('KeyD');if(best[0]<-.38)want.add('KeyA');if(best[1]>.38)want.add('KeyS');if(best[1]<-.38)want.add('KeyW');
  held.forEach(c=>{if(!want.has(c)){key('keyup',c);held.delete(c)}});want.forEach(c=>{if(!held.has(c)){key('keydown',c);held.add(c)}});
  if(near<45&&s.dashCooldown<=0){key('keydown','Space');key('keyup','Space')}};
 requestAnimationFrame(tick)};
