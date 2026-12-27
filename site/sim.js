// Isla Bochinche: simulation. World is N x N tiles; H holds corner heights. 1 month = MO seconds.
const N=56,MO=12,NN=N*N,HZ=39;let G=null,MUTE=false;
const idx=(x,y)=>y*N+x,inb=(x,y)=>x>=0&&y>=0&&x<N&&y<N,cl=(v,a,b)=>v<a?a:v>b?b:v,ch=(x,y)=>y*(N+1)+x;
function rng(s){return()=>{s|=0;s=s+0x6D2B79F5|0;let t=Math.imul(s^s>>>15,1|s);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296}}
const R=Math.random,pick=a=>a[R()*a.length|0];
function noise2(seed){const r=rng(seed),P=new Float32Array(4096);for(let i=0;i<4096;i++)P[i]=r();const at=(x,y)=>P[(x&63)+(y&63)*64];
 return(x,y)=>{const a=Math.floor(x),b=Math.floor(y);let u=x-a,v=y-b;u=u*u*(3-2*u);v=v*v*(3-2*v);return(at(a,b)*(1-u)+at(a+1,b)*u)*(1-v)+(at(a,b+1)*(1-u)+at(a+1,b+1)*u)*v}}
const hooks={say(){},ask(){},over(){},terrain(){},fell(){},sfx(){},static(){}};
function say(t,kind='',at=null){G.log.unshift({t,k:kind,m:G.month,at});G.log.length=Math.min(G.log.length,40);if(!MUTE)hooks.say(t,kind,at)}
const fac=(k,v)=>{const f=G.fac.find(f=>f.k==k);f.bonus=cl(f.bonus+v,-40,40)},mood=v=>{G.mood=cl(G.mood+v,-25,25)},need=(k,v)=>{for(const p of G.P)p.nd[k]=cl(p.nd[k]+v,0,100)};
const addStock=(b,g,q)=>{b.stock[g]=(b.stock[g]||0)+q};
const year=()=>1952+Math.floor(G.month/12),MN='January,February,March,April,May,June,July,August,September,October,November,December'.split(',');
const dateS=(m=G.month)=>MN[m%12].slice(0,3)+' '+(1952+Math.floor(m/12));

function newGame(o){
 G={v:1,seed:o.seed,scn:o.scn,trait:o.trait,name:o.name,t:0,month:0,mt:0,money:o.scn=='free'?25000:o.scn=='hard'?-6000+7500:12000,loan:o.scn=='hard'?6000:0,slush:0,nid:1,B:[],P:[],T:[],H:[],tree:new Array(NN).fill(0),ore:new Array(NN).fill(0),road:new Array(NN).fill(0),occ:new Array(NN).fill(0),field:new Array(NN).fill(0),wet:[],
 price:{},fac:FAC.map(f=>({k:f.k,a:50,bonus:0,req:null})),rel:{n:50,e:50},dec:{},cd:{},mood:0,liberty:62,crimeMod:0,rebels:o.scn=='hard'?4:0,raidAt:o.scn=='hard'?14:0,adv:0,strike:0,vow:null,coupAt:0,log:[],hist:[],yr:{inc:0,exp:0,exportv:0},lastYr:{inc:0,exp:0,exportv:0},luxury:0,exportsTot:0,ship:{st:'away',t:0,next:14},m:{},elect:null,won:false,over:false,evAt:9,reqAt:7,terms:1,tut:0,cut:0,born:0,arrived:0};
 for(const k in GOODS)G.price[k]=GOODS[k].p;
 genWorld(o.seed);
 const T=TRAITS.find(t=>t.k==o.trait);if(o.trait=='farmer')fac('growers',14);if(o.trait=='trader')fac('harbour',14);if(o.trait=='officer'){fac('garrison',14);G.liberty-=8}if(o.trait=='teacher')mood(8);
 for(let i=0;i<34;i++)spawn(G.home.x+R()*8-4,G.home.y+R()*8-4,{age:18+R()*34,edu:i<5?1:0});
 for(let i=0;i<6;i++)spawn(G.home.x+R()*8-4,G.home.y+R()*8-4,{age:3+R()*11});
 metrics();monthlyJobs();return G}

function genWorld(seed){
 const r=rng(seed),n1=noise2(seed+1),n2=noise2(seed+2),n3=noise2(seed+3),n4=noise2(seed+4),W=N+1,H=G.H=new Array(W*W);const cx=N/2-2,cy=N/2,ph=r()*6.28,hillA=r()*6.28;
 const hx=cx+Math.cos(hillA)*N*.17,hy=cy+Math.sin(hillA)*N*.17;
 for(let y=0;y<W;y++)for(let x=0;x<W;x++){const dx=(x-cx)/(N*.44),dy=(y-cy)/(N*.44),a=Math.atan2(dy,dx),d=Math.hypot(dx,dy)*(1+.13*Math.sin(a*3+ph)+.07*Math.sin(a*5+ph*2));
  let h=(1-d)*1.7+(n1(x*.13,y*.13)-.5)*.9+(n2(x*.3,y*.3)-.5)*.22;h=h>0?h*.55+Math.pow(h,2)*.12:h*1.3;
  const q=Math.hypot(x-hx,y-hy)/11;if(q<1&&h>0)h+=1.9*Math.pow(Math.cos(q*Math.PI/2),2)*(.65+n2(x*.22+9,y*.22)*.7)*Math.min(1,h*2.2);
  const e=Math.min(x,y,N-x,N-y);if(e<4)h=Math.min(h,-.4-(4-e)*.3);H[ch(x,y)]=cl(h,-2,4)}
 // harbour on the easternmost stretch of coast
 let best=-1,by=0;for(let y=16;y<N-16;y++){let x=N-1;while(x>0&&H[ch(x,y+2)]<.05)x--;const s=x-Math.abs(y-cy)*.15;if(s>best){best=s;by=y}}
 let x=N-1;while(x>0&&H[ch(x,by+2)]<.05)x--;const dx=Math.min(N-10,Math.max(x-1,20));
 for(let yy=0;yy<W;yy++)for(let xx=0;xx<W;xx++){const i=ch(xx,yy);const lim=dx+4.2-(1-cl(1-Math.max(0,Math.abs(yy-by-2)-3)/4,0,1))*(.6+n2(yy*.23,3)*4.5);if(xx>lim-3)H[i]=Math.min(H[i],xx>=dx+4?-.5-(xx-dx-4)*.15:(lim-xx)*.17+(n1(xx*.5,yy*.5)-.5)*.12);
  if(yy>=by-1&&yy<=by+5&&xx>=dx-1){if(xx<=dx+2)H[i]=.2;else H[i]=xx<=dx+3&&yy>=by&&yy<=by+4?-.25:Math.min(H[i],-.45)}}
 // town site: gentlest 5x5 a walk inland
 let bs=1e9,px=0,py=0;for(let y=8;y<N-13;y++)for(let x=8;x<N-13;x++){const d=Math.hypot(x+2.5-dx,y+2.5-by-2);if(d<11||d>19)continue;let mn=9,mx=-9;for(let j=-2;j<=7;j++)for(let i=-2;i<=7;i++){const h=H[ch(x+i,y+j)];mn=Math.min(mn,h);mx=Math.max(mx,h)}if(mn<.12)continue;const s=(mx-mn)*8+Math.abs(d-14)*.3;if(s<bs){bs=s;px=x;py=y}}
 if(bs>1e8){px=dx-17;py=by-1;for(let j=-3;j<9;j++)for(let i=-3;i<14;i++)H[ch(px+i,py+j)]=Math.max(H[ch(px+i,py+j)],.3)}
 G.home={x:px+2.5,y:py+6.5};G.dockpos={x:dx,y:by};
 for(let y=0;y<N;y++)for(let x=0;x<N;x++){const h=hAt(x+.5,y+.5),i=idx(x,y);G.wet[i]=+cl(n3(x*.11,y*.11)*1.5-.25,0,1).toFixed(2);
  if(h>.1){const f=n4(x*.17,y*.17)+n1(x*.6,y*.6)*.25;if(f>.72&&r()<.82||r()<.04)G.tree[i]=1+(h>1.3?3+(r()*3|0):h<.35?(r()*3|0):G.wet[i]>.55?[0,2,3,4,6,6][r()*6|0]:[0,1,3,4,5,2][r()*6|0]);else if(r()<.05)G.tree[i]=8+(r()*3|0)}}
 let k=0;for(let t=0;t<900&&k<4;t++){const x=6+r()*(N-12)|0,y=6+r()*(N-12)|0,h=hAt(x+.5,y+.5);if(h<(t<500?1:.5)||Math.hypot(x-px-2,y-py-2)<9)continue;if(G.ore.some((o,i)=>o&&Math.hypot(i%N-x,(i/N|0)-y)<8))continue;k++;
  for(let j=-1;j<=1;j++)for(let i=-1;i<=1;i++)if(r()<.7&&inb(x+i,y+j)){G.ore[idx(x+i,y+j)]=90;G.tree[idx(x+i,y+j)]=0}}
 put('dock',dx,by,1);put('palace',px,py,1);
 const free=(k,cx,cy,o)=>{let b=null,bd=1e9;for(let y=2;y<N-4;y++)for(let x=2;x<N-4;x++){const d=Math.hypot(x-cx,y-cy)+(o?-o(x,y)*7:0);if(d<bd&&canPlace(k,x,y,1).ok){bd=d;b=[x,y]}}return b};
 // main road from the front of Government House to the quay
 const a={x:px+5,y:py+2},z={x:dx-1,y:by+2};const p=route(a.x,a.y,(x,y)=>x==z.x&&y==z.y,z.x,z.y);if(p)for(const i of p)setRoad(i);setRoad(idx(a.x,a.y));for(let j=-1;j<=5;j++)for(const[u,v]of[[px+5,py+j],[px+j,py+5]])if(inb(u,v)&&G.tree[idx(u,v)]<99&&walk(u,v))setRoad(idx(u,v));
 for(const [k,ox,oy,f] of [['depot',dx-4,by+5],['yard',px+7,py+4],['house',px-3,py+2],['house',px-3,py+5],['house',px+1,py+7],['house',px+7,py-1]]){const q=free(k,ox,oy);if(q)put(k,q[0],q[1],1)}
 let q=free('farm',px-6,py+8,(x,y)=>soil('maize',x,y));if(q)put('farm',q[0],q[1],1).crop='maize';q=free('farm',px+8,py+10,(x,y)=>soil('sugar',x,y)*1.3);if(q)put('farm',q[0],q[1],1).crop='sugar';
 for(const b of G.B)if(b.k=='farm'){claim(b);for(const i of b.fl)b.gr[i]=.3+R()*.6;addStock(b,b.crop,b.crop=='maize'?26:8)}}
const hAt=(x,y)=>{const H=G.H,a=cl(Math.floor(x),0,N-1),b=cl(Math.floor(y),0,N-1),u=cl(x-a,0,1),v=cl(y-b,0,1),i=ch(a,b),W=N+1;return(H[i]*(1-u)+H[i+1]*u)*(1-v)+(H[i+W]*(1-u)+H[i+W+1]*u)*v};
const land=(x,y)=>{const i=ch(x,y),H=G.H;return Math.min(H[i],H[i+1],H[i+N+1],H[i+N+2])>.03};
const bAt=(x,y)=>{const o=inb(x,y)&&G.occ[idx(x,y)];return o?B(o):null};let _bm=null,_bn=-1;
function B(id){if(!_bm||_bn!=G.B){_bm=new Map(G.B.map(b=>[b.id,b]));_bn=G.B}return _bm.get(id)}
const P=id=>{if(!G._pm)G._pm=new Map(G.P.map(p=>[p.id,p]));return G._pm.get(id)};
const walk=(x,y)=>inb(x,y)&&!G.occ[idx(x,y)]&&land(x,y);
function soil(c,x,y){const w=G.wet[idx(cl(x,0,N-1),cl(y,0,N-1))],h=hAt(x+.5,y+.5);if(h<.05)return 0;const s={maize:.62+.3*w-.12*h,banana:1.25*w-.18*h+.05,sugar:1-Math.abs(w-.55)*1.5-.22*h,tobacco:1.05-w*1.05-.12*h,coffee:(h-.45)*.95-.1+w*.2}[c];return cl(s,.05,1)}
function setRoad(i){G.road[i]=1;G.tree[i]=0;if(G.field[i]){const b=B(G.field[i]);if(b){b.fl=b.fl.filter(q=>q!=i)}G.field[i]=0}}
function nearWater(x,y,n){for(let j=-1;j<=n;j++)for(let i=-1;i<=n;i++)if(inb(x+i,y+j)&&hAt(x+i+.5,y+j+.5)<-.02)return true;return false}
function canPlace(k,x,y,free){const d=BLD[k],n=d.n;let mn=9,mx=-9;
 for(let j=0;j<=n;j++)for(let i=0;i<=n;i++){if(!inb(x+i,y+j)&&(i<n&&j<n))return{ok:0,why:'Off the map'};const h=G.H[ch(cl(x+i,0,N),cl(y+j,0,N))];mn=Math.min(mn,h);mx=Math.max(mx,h)}
 for(let j=0;j<n;j++)for(let i=0;i<n;i++){const q=idx(x+i,y+j);if(G.occ[q])return{ok:0,why:'Something is already here'};if(G.road[q])return{ok:0,why:'The road is in the way'};if(free&&G.field[q])return{ok:0,why:''}}
 if(d.coast?mn<-.28||mx<.05:mn<.04)return{ok:0,why:d.coast?'Needs a little more dry ground':'Too close to the water'};if(mx-mn>(d.coast?.9:.85+n*.08))return{ok:0,why:'Too steep'};
 if(d.coast&&!nearWater(x,y,n))return{ok:0,why:'Must stand by the sea'};
 if(d.ore){let o=0;for(let j=-3;j<n+3;j++)for(let i=-3;i<n+3;i++)if(inb(x+i,y+j)&&G.ore[idx(x+i,y+j)])o++;if(!o)return{ok:0,why:'No copper within reach'}}
 if(!free&&G.money<d.cost)return{ok:0,why:'Not enough money'};
 let acc=0;for(let i=0;i<n;i++)if(walk(x+i,y-1)||walk(x+i,y+n)||walk(x-1,y+i)||walk(x+n,y+i))acc=1;if(!acc)return{ok:0,why:'No way in'};if(!free&&!reach(x,y,n))return{ok:0,why:'This would wall something off'};return{ok:1}}
// flood from the quay: every building, plus the new footprint, must stay reachable
function reach(x,y,n){const seen=new Uint8Array(NN),blk=(u,v)=>u>=x&&v>=y&&u<x+n&&v<y+n,q=[],d=G.B[0];const add=(u,v)=>{if(walk(u,v)&&!blk(u,v)&&!seen[idx(u,v)]){seen[idx(u,v)]=1;q.push(u,v)}};
 for(let j=0;j<d.n;j++)add(d.x-1,d.y+j);while(q.length){const v=q.pop(),u=q.pop();add(u+1,v);add(u-1,v);add(u,v+1);add(u,v-1)}
 const ok=(bx,by,m)=>{for(let i=0;i<m;i++)for(const[u,v]of[[bx+i,by-1],[bx+i,by+m],[bx-1,by+i],[bx+m,by+i]])if(inb(u,v)&&seen[idx(u,v)])return true;return false};
 if(!ok(x,y,n))return false;for(const b of G.B)if(!ok(b.x,b.y,b.n)){let had=false;for(let i=0;i<b.n;i++)if(walk(b.x+i,b.y-1)||walk(b.x+i,b.y+b.n)||walk(b.x-1,b.y+i)||walk(b.x+b.n,b.y+i))had=true;if(had)return false}return true}
function flatten(x,y,n,coast){const H=G.H,lock=new Set;for(const b of G.B)for(let j=0;j<=b.n;j++)for(let i=0;i<=b.n;i++)lock.add(ch(b.x+i,b.y+j));
 let s=0,c=0,L=null;for(let j=0;j<=n;j++)for(let i=0;i<=n;i++){const q=ch(x+i,y+j);if(lock.has(q))L=L==null?H[q]:L;s+=H[q];c++}let m=Math.max(coast?.16:.12,L!=null&&Math.abs(L-s/c)<.35?L:s/c);
 const mine=new Set;for(let j=0;j<=n;j++)for(let i=0;i<=n;i++){const q=ch(x+i,y+j);mine.add(q);if(!lock.has(q))H[q]=m}
 for(let p=0;p<5;p++)for(let r=1;r<5;r++)for(let j=-r;j<=n+r;j++)for(let i=-r;i<=n+r;i++){const u=x+i,v=y+j;if(u<1||v<1||u>=N||v>=N)continue;const q=ch(u,v);if(lock.has(q)||mine.has(q)||H[q]<0)continue;
  for(const w of[q-1,q+1,q-N-1,q+N+1]){const d=H[q]-H[w];if(H[w]>0&&Math.abs(d)>.42)H[q]=H[w]+Math.sign(d)*.42}}}
function put(k,x,y,done){const d=BLD[k];if(k!='dock')flatten(x,y,d.n,d.coast);
 const b={id:G.nid++,k,x,y,n:d.n,done:!!done,prog:done?1:0,stock:{},wage:d.wage||0,staff:[],here:0,v:R()*3|0,open:d.jobs||0,rent:1,res:{},made:0,since:G.month};if(k=='farm'){b.crop='maize';b.fl=[];b.gr={}}
 for(let j=0;j<d.n;j++)for(let i=0;i<d.n;i++){const q=idx(x+i,y+j);G.occ[q]=b.id;G.tree[q]=0;if(d.n<9&&G.field[q]){const f=B(G.field[q]);if(f)f.fl=f.fl.filter(z=>z!=q);G.field[q]=0}}
 G.B=G.B.concat(b);return b}
const FIELDS=11;
function fieldSpots(x,y,crop){const c=[];for(let j=-4;j<6;j++)for(let i=-4;i<6;i++){const u=x+i,v=y+j;if(!inb(u,v)||(i>=0&&j>=0&&i<2&&j<2))continue;const q=idx(u,v);if(G.occ[q]||G.road[q]||G.field[q]||!land(u,v)||G.ore[q])continue;const h=G.H,a=ch(u,v),s=Math.max(h[a],h[a+1],h[a+N+1],h[a+N+2])-Math.min(h[a],h[a+1],h[a+N+1],h[a+N+2]);if(s>.75)continue;const d=Math.max(Math.abs(i-.5),Math.abs(j-.5));if(d>3.6)continue;c.push([d-soil(crop,u,v)*.8+(G.tree[q]?.3:0)+Math.hypot(i-.5,j-.5)*.1,q])}
 return c.sort((a,b)=>a[0]-b[0]).slice(0,FIELDS).map(a=>a[1])}
function claim(b){for(const i of fieldSpots(b.x,b.y,b.crop)){b.fl.push(i);b.gr[i]=0;G.field[i]=b.id;G.tree[i]=0}}
function build(k,x,y){const c=canPlace(k,x,y);if(!c.ok)return c;spend(BLD[k].cost);const b=put(k,x,y,0);if(k=='farm')b.crop=G.lastCrop||'maize';G.touched=1;hooks.sfx('place');hooks.terrain(x-5,y-5,b.n+10);return{ok:1,b}}
function finish(b){b.done=true;b.prog=1;if(b.k=='farm')claim(b);const d=BLD[b.k];say(d.name+' is finished.','good',[b.x+b.n/2,b.y+b.n/2]);hooks.sfx('done');hooks.terrain(b.x-5,b.y-5,b.n+10)}
function demolish(b){if(b.k=='palace'||b.k=='dock')return false;for(const id of b.staff){const p=P(id);if(p){p.job=0;free(p)}}for(const p of G.P){if(p.home==b.id)p.home=0;if(p.tg==b.id||p.in==b.id)free(p)}
 for(let j=0;j<b.n;j++)for(let i=0;i<b.n;i++)G.occ[idx(b.x+i,b.y+j)]=0;if(b.fl)for(const i of b.fl)G.field[i]=0;G.B=G.B.filter(q=>q!=b);if(!b.done)G.money+=BLD[b.k].cost*(1-b.prog)|0;hooks.terrain(b.x-5,b.y-5,b.n+10);return true}
const spend=v=>{G.money-=v;G.yr.exp+=v},earn=v=>{G.money+=v;G.yr.inc+=v};
// A* over tiles; goal is a predicate, (gx,gy) guides the search
const _g=new Float32Array(NN),_f=new Int32Array(NN),_s=new Int32Array(NN);let _st=0;
function route(sx,sy,goal,gx,gy){sx|=0;sy|=0;if(!inb(sx,sy))return null;_st++;const hp=[],hk=[];const push=(i,k)=>{let c=hp.length;hp.push(i);hk.push(k);while(c){const p=c-1>>1;if(hk[p]<=k)break;hp[c]=hp[p];hk[c]=hk[p];c=p}hp[c]=i;hk[c]=k};
 const pop=()=>{const r=hp[0],i=hp.pop(),k=hk.pop(),n=hp.length;if(n){let c=0;for(;;){let q=2*c+1;if(q>=n)break;if(q+1<n&&hk[q+1]<hk[q])q++;if(hk[q]>=k)break;hp[c]=hp[q];hk[c]=hk[q];c=q}hp[c]=i;hk[c]=k}return r};
 const s=idx(sx,sy);_g[s]=0;_f[s]=-1;_s[s]=_st;push(s,0);const done=new Set;
 while(hp.length){const c=pop();if(done.has(c))continue;done.add(c);const x=c%N,y=c/N|0;if(goal(x,y)){const p=[];let q=c;while(q!=-1){p.push(q);q=_f[q]}return p.reverse()}
  for(let d=0;d<4;d++){const u=x+(d==0)-(d==1),v=y+(d==2)-(d==3);if(!walk(u,v))continue;const i=idx(u,v),g=_g[c]+(G.road[i]?1:G.tree[i]?2.8:G.field[i]?2.3:2);if(_s[i]!=_st||g<_g[i]){_s[i]=_st;_g[i]=g;_f[i]=c;push(i,g+Math.abs(u-gx)+Math.abs(v-gy))}}}
 return null}
const touch=b=>(x,y)=>x>=b.x-1&&x<=b.x+b.n&&y>=b.y-1&&y<=b.y+b.n&&((x>=b.x&&x<b.x+b.n)||(y>=b.y&&y<b.y+b.n));
// ---- people
function spawn(x,y,o={}){const f=R()<.5,p={id:G.nid++,nm:pick(f?NAMES_F:NAMES_M)+' '+(o.sur||pick(SURN)),f,age:o.age??20+R()*20,edu:o.edu||0,sch:0,job:0,home:0,x:x,y:y,nd:{food:50+R()*45,rest:55+R()*40,faith:40+R()*30,fun:45+R()*30,health:60+R()*30},lean:R()*6|0,sat:50,st:'idle',tm:R()*3,tg:0,in:0,d:R()*4|0,w:0,o:o.o||null,low:0};
 let i=0;while(!walk(p.x|0,p.y|0)&&i++<60){p.x=x+(R()-.5)*(2+i*.3);p.y=y+(R()-.5)*(2+i*.3)}p.x=(p.x|0)+.5;p.y=(p.y|0)+.5;G.P.push(p);G._pm=null;return p}
const kid=p=>p.age<16,old=p=>p.age>66;
function outfit(p){if(p.tour)return'tourist';if(kid(p))return'kid';const b=p.job&&B(p.job);if(b){const k=b.k;if(k=='garrison'||k=='police')return'soldier';if(k=='depot')return p.cg?'hauler':'worker';if(k=='yard')return'builder';if(k=='church')return'priest';if(k=='farm'||k=='logging')return p.f&&p.id%2?'woman2':'farmer';if(!p.f&&(k=='mine'||k=='dock'||k=='distillery'))return'worker'}return p.f?(p.id%2?'woman':'woman2'):p.id%3?'gent':'worker'}
function free(p){if(p.in){const b=B(p.in);if(b)b.here=Math.max(0,b.here-1)}if(p.hl){const s=B(p.hl.from);if(s)s.res[p.hl.g]=Math.max(0,(s.res[p.hl.g]||0)-p.hl.q);p.hl=null}p.in=0;p.st='idle';p.tm=.2+R()*.5;p.tg=0;p.act='';p.path=null;p.cg=null}
function go(p,b,act){const q=route(p.x,p.y,touch(b),b.x+b.n/2,b.y+b.n/2);if(!q)return false;p.path=q;p.pi=0;p.st='walk';p.tg=b.id;p.act=act;return true}
function goTile(p,i,act){const x=i%N,y=i/N|0,q=route(p.x,p.y,(u,v)=>u==x&&v==y,x,y);if(!q)return false;p.path=q;p.pi=0;p.st='walk';p.tg=0;p.act=act;return true}
const dist=(p,b)=>Math.abs(p.x-b.x-b.n/2)+Math.abs(p.y-b.y-b.n/2);
function nearest(p,f,w){let r=null,bd=1e9;for(const b of G.B)if(b.done&&!b.dmg&&f(b)){const d=dist(p,b)-(w?w(b):0);if(d<bd){bd=d;r=b}}return r}
const staffN=b=>b.staff.length,svcCap=b=>{const d=BLD[b.k];return d.free?d.cap:Math.ceil(d.cap*staffN(b)/d.jobs*(d.pw&&!b.on?.35:1))};
const foodIn=b=>{let s=0;for(const g in b.stock)if(GOODS[g].food)s+=b.stock[g];return s};
const hasFood=b=>(b.k=='market'&&staffN(b)||b.k=='farm'||b.k=='wharf'||b.k=='ranch')&&foodIn(b)>=.4;
function svc(p,k){return nearest(p,b=>{const d=BLD[b.k];return d.svc==k&&b.here<svcCap(b)&&(!d.tour||p.tour)&&!(d.adult&&kid(p))},b=>BLD[b.k].q*.22)}
function decide(p){const n=p.nd;
 if(n.food<46){const b=nearest(p,hasFood,b=>b.k=='market'?8:0);if(b&&go(p,b,'eat'))return}
 if(n.rest<34){const h=p.home&&B(p.home);if(h&&go(p,h,'rest'))return;p.st='in';p.act='rough';p.tm=6;return}
 if(!kid(p)||p.age>5){let w=null,lo=47;for(const k of['fun','faith','health'])if(n[k]<lo){const b=svc(p,k);if(b){lo=n[k];w=[b,k]}}if(w&&R()<.85&&go(p,w[0],w[1]))return}
 if(kid(p)&&p.age>5&&p.sch<4){const b=svc(p,'school');if(b&&go(p,b,'school'))return}
 if(p.edu==1&&p.age<42&&p.age>=16&&R()<.3){const b=svc(p,'college');if(b&&go(p,b,'college'))return}
 const j=p.job&&B(p.job);if(j&&j.done&&!j.dmg&&!G.strike){if(work(p,j))return}
 // stroll
 for(let t=0;t<6;t++){const a=p.home&&B(p.home)||G.B[1],x=(a.x+R()*9-3)|0,y=(a.y+R()*9-3)|0;if(walk(x,y)&&goTile(p,idx(x,y),'stroll'))return}p.tm=2}
function work(p,j){const k=j.k;
 if(k=='farm'){if(!j.fl.length)return false;p.left=4;return fieldGo(p,j)}
 if(k=='logging'){if(G.dec.forest)return go(p,j,'work');let bi=-1,bd=1e9;for(let v=-9;v<=10;v++)for(let u=-9;u<=10;u++)if(inb(j.x+u,j.y+v)){const i=idx(j.x+u,j.y+v),t=G.tree[i];if(t&&t<8&&!(G.felling&&G.felling[i])){const d=Math.abs(u)+Math.abs(v)+R()*2;if(d<bd){bd=d;bi=i}}}if(bi<0)return go(p,j,'work');return goTile(p,bi,'chop')}
 if(k=='yard'){let s=null,bd=1e9;for(const b of G.B)if(!b.done||b.fix){const d=dist(p,b)*.3+b.id*.05+(b.crew||0)*4;if(d<bd){bd=d;s=b}}if(s){s.crew=(s.crew||0)+1;if(go(p,s,'build'))return true;s.crew--}return go(p,j,'work')}
 if(k=='depot'){if(haul(p))return true;return go(p,j,'work')}
 return go(p,j,'work')}
function fieldGo(p,j){if(!j.fl.length)return false;let i=j.fl[R()*j.fl.length|0];for(const q of j.fl)if((j.gr[q]||0)>=1&&R()<.6)i=q;return goTile(p,i,'tend')}
function haul(p){let bs=0,bj=null;for(const s of G.B){if(!s.done||s.k=='dock'||s.k=='market')continue;const d=BLD[s.k];for(const g in s.stock){if(d.in==g)continue;const q=s.stock[g]-(s.res[g]||0);if(q<6)continue;let to=null,w=0;
   if(GOODS[g].food){to=nearest(s2p(s),b=>b.k=='market'&&foodIn(b)<34,null);w=2.2;const fc=nearest(s2p(s),b=>BLD[b.k].in==g&&(b.stock[g]||0)<16&&staffN(b),null);if(fc&&(!to||R()<.45)){to=fc;w=1.7}if(!to){if(q<16)continue;to=G.B[0];w=.8}}
   else{to=nearest(s2p(s),b=>BLD[b.k].in==g&&(b.stock[g]||0)+(b.inc||0)<16&&staffN(b),null);w=1.7;if(!to){to=G.B[0];w=1.2}}
   const sc=w*Math.min(q,24)/(9+dist(p,s)+dist(s2p(s),to));if(sc>bs){bs=sc;bj={from:s.id,to:to.id,g,q:Math.min(24,Math.floor(q))}}}}
 if(!bj)return false;const s=B(bj.from);if(!go(p,s,'load'))return false;s.res[bj.g]=(s.res[bj.g]||0)+bj.q;p.hl=bj;return true}
const s2p=s=>({x:s.x+s.n/2,y:s.y+s.n/2});
function enter(p,b,t){p.st='in';p.in=b.id;b.here++;p.tm=t}
function arrive(p){const b=p.tg&&B(p.tg),a=p.act;if(p.tg&&(!b)){free(p);return}
 switch(a){
 case'eat':if(!hasFood(b)){free(p);p.tm=1.5;return}enter(p,b,2.5);break;
 case'rest':enter(p,b,8);break;case'fun':case'faith':case'health':case'school':case'college':if(b.here>=svcCap(b)){free(p);if(a in p.nd)p.nd[a]=Math.min(100,p.nd[a]+4);return}enter(p,b,a=='school'||a=='college'?9:5);break;
 case'work':enter(p,b,14);break;case'build':{p.d=p.x<b.x?0:p.x>b.x+b.n?2:p.y<b.y?1:3;p.st='at';p.tm=b.done&&!b.fix?.1:9;break}
 case'tend':p.st='at';p.tm=3.2;break;case'chop':p.st='at';p.tm=5;break;
 case'load':{const h=p.hl,q=Math.min(h.q,b.stock[h.g]||0);b.res[h.g]=Math.max(0,(b.res[h.g]||0)-h.q);if(q<1){p.hl=null;free(p);return}b.stock[h.g]-=q;const to=B(h.to);p.hl=null;p.cg={g:h.g,q};if(!to||!go(p,to,'drop')){addStock(b,h.g,q);p.cg=null;free(p)}break}
 case'drop':addStock(b,p.cg.g,p.cg.q);p.cg=null;p.trips=(p.trips||0)+1;if(p.trips%6&&p.nd.food>40&&p.nd.rest>30&&haul(p))return;free(p);break;
 default:free(p);p.tm=1+R()*2}}
function finishAct(p){const b=p.in?B(p.in):p.tg?B(p.tg):null,a=p.act,n=p.nd;
 switch(a){
 case'eat':if(b){let q=.4;for(const g in b.stock)if(GOODS[g].food&&b.stock[g]>0){const u=Math.min(q,b.stock[g]);b.stock[g]-=u;q-=u;if(p.last!=g){n.food=Math.min(100,n.food+8);p.last=g}if(q<=0)break}n.food=Math.min(100,n.food+58);if(b.k=='market'&&!G.dec.bread&&!kid(p))earn(.4)}break;
 case'rest':n.rest=Math.min(100,n.rest+66);break;case'rough':n.rest=Math.min(62,n.rest+34);if(!p.home&&!kid(p)&&R()<.35)shack(p);break;
 case'fun':case'faith':case'health':if(b){const d=BLD[b.k];n[a]=Math.min(100,n[a]+d.q*.62*(kid(p)?1.2:1));if(d.fee&&!kid(p))earn(d.fee*(p.tour?2.6:1));if(b.k=='restaurant')n.food=Math.min(100,n.food+38)}break;
 case'school':p.sch+=(G.trait=='teacher'?.2:.13);n.fun=Math.min(100,n.fun+6);break;
 case'college':p.sch2=(p.sch2||0)+.1;if(p.sch2>=1)p.edu=2;break;
 case'tend':{const j=p.job&&B(p.job);if(j&&j.k=='farm'&&j.fl.length){const i=idx(p.x|0,p.y|0);if(j.fl.includes(i)){let g=j.gr[i]||0;if(g>=1){const q=5.6*(.35+.85*soil(j.crop,i%N,i/N|0))*(G.trait=='farmer'?1.25:1)*(G.drought?.55:1)*(j.crop=='maize'?1.3:1);addStock(j,j.crop,q);j.made+=q;g=0}else g=Math.min(1,g+(G.dec.sunday?.32:.36));j.gr[i]=g}
   if(--p.left>0&&n.food>25&&n.rest>18&&fieldGo(p,j))return}break}
 case'chop':{const i=idx(p.x|0,p.y|0),j=p.job&&B(p.job);if(j&&G.tree[i]){hooks.fell(i,G.tree[i],p.d);G.tree[i]=0;G.cut++;addStock(j,'logs',3.2);j.made+=3.2;hooks.static();if(!go(p,j,'stroll'))free(p);return}break}
 case'build':{const s=p.tg&&B(p.tg);if(s)s.crew=Math.max(0,(s.crew||1)-1);break}}
 free(p)}
function shack(p){for(let t=0;t<30;t++){const a=p.job&&B(p.job)||G.B[1],x=(a.x+R()*14-6)|0,y=(a.y+R()*14-6)|0;if(!inb(x,y)||G.field[idx(x,y)]||x<2||y<2||x>N-3||y>N-3)continue;if(canPlace('shack',x,y,1).ok&&reach(x,y,1)){const b=put('shack',x,y,1);p.home=b.id;hooks.terrain(x-2,y-2,5);return}}}
const SP=2.7;
function stepP(p,dt){if(p.jail)return;const n=p.nd;if(!p.tour){const fr=G.dec.bread?.72:1;n.food-=.72*dt*fr;n.rest-=.58*dt;n.faith-=.17*dt;n.fun-=.25*dt;n.health-=.125*dt*(G.m.pol>30?1.4:1);for(const k in n)if(n[k]<0)n[k]=0}
 if(p.st=='walk'){let m=SP*dt*(p.cg?.85:1);const c=idx(p.x|0,p.y|0);if(!G.road[c])m*=.72;p.w+=m;
  while(m>0&&p.path){const i=p.path[p.pi];if(i==null){p.path=null;arrive(p);return}const x=i%N,y=i/N|0;if(p.pi&&!walk(x,y)){const a=p.act;if(a=='build'){const s=B(p.tg);if(s)s.crew=Math.max(0,(s.crew||1)-1)}if(p.cg)addStock(G.B[0],p.cg.g,p.cg.q);free(p);return}
   const dx=x+.5-p.x,dy=y+.5-p.y,d=Math.abs(dx)+Math.abs(dy);if(d>.01)p.d=Math.abs(dx)>Math.abs(dy)?(dx>0?0:2):(dy>0?1:3);if(d<=m){p.x=x+.5;p.y=y+.5;m-=d;p.pi++}else{const s=m/Math.hypot(dx,dy);p.x+=dx*s;p.y+=dy*s;m=0}}
  return}
 p.tm-=dt;
 if(p.st=='in'&&p.act=='work'&&p.in){const b=B(p.in);if(b){const d=BLD[b.k];if(d.out){let r=d.rate*dt*(.7+.6*p.sat/100)*(d.pw&&!b.on?.3:1)*(G.dec.sunday?.9:1);if(d.ore){r=mineOre(b,r)}if(d.in){r=Math.min(r,(b.stock[d.in]||0)/2);b.stock[d.in]=(b.stock[d.in]||0)-r*2}addStock(b,d.out,r);b.made+=r;b.busy=r>0?1:(b.busy||0)*.99}}}
 if(p.st=='at'&&p.act=='build'){const s=B(p.tg);if(s&&!s.done){s.prog+=dt/(5+BLD[s.k].cost/85);if(s.prog>=1)finish(s)}else if(s&&s.fix){s.fix-=dt*.12;if(s.fix<=0){s.fix=0;s.dmg=0;say(BLD[s.k].name+' is repaired.','good')}}else p.tm=0}
 if(p.tm<=0){if(p.st=='idle'){if(p.tour)tourist(p);else decide(p)}else if(p.st=='in'||p.st=='at')finishAct(p)}}
function mineOre(b,r){for(let j=-3;j<b.n+3;j++)for(let i=-3;i<b.n+3;i++)if(inb(b.x+i,b.y+j)){const q=idx(b.x+i,b.y+j);if(G.ore[q]>0){G.ore[q]=Math.max(0,G.ore[q]-r);if(!G.ore[q]){hooks.terrain(b.x+i-1,b.y+j-1,3)}return r}}if(!b.dry){b.dry=1;say('The copper seam by the mine is worked out.','bad',[b.x,b.y])}return 0}
// ---- visitors
function tourist(p){if(p.until<G.month){p.gone=1;return}const r=R();const b=r<.55?svc(p,'fun'):r<.8?p.home&&B(p.home):null;if(b&&go(p,b,b.id==p.home?'rest':'fun'))return;for(let t=0;t<5;t++){const a=B(p.home)||G.B[1],x=(a.x+R()*13-5)|0,y=(a.y+R()*13-5)|0;if(walk(x,y)&&goTile(p,idx(x,y),'stroll'))return}p.tm=2}
const airOn=()=>G.B.some(b=>b.k=='airstrip'&&b.done&&!b.dmg&&b.on&&staffN(b)),allure=()=>cl(30+(G.adv>0?16:0)+(airOn()?12:0)+G.m.beauty*.55-G.m.crime*.5-G.m.pol*.35+G.m.funB*4-G.rebels*2,5,100);
// ---- clock
let _q=0;
function step(dt){if(G.over)return;G.t+=dt;G.mt+=dt;for(let i=G.P.length;i--;){const p=G.P[i];if(!p.gone)stepP(p,dt)}for(const p of G.T)stepP(p,dt);if(G.T.some(p=>p.gone)){for(const p of G.T)if(p.gone&&p.in)free(p);G.T=G.T.filter(p=>!p.gone)}
 for(const b of G.B)if(!b.done){b.prog+=dt*.12/(5+BLD[b.k].cost/85);if(b.prog>=1)finish(b)}
 shipStep(dt);if((_q+=dt)>1){_q=0;hire(3);grid()}
 if(G.mt>=MO){G.mt-=MO;G.month++;monthly()}}
function shipStep(dt){const s=G.ship;if(s.st=='away'){s.next-=dt;if(s.next<=0){s.st='in';s.t=0;hooks.sfx('horn')}}else if(s.st=='in'){s.t+=dt/7;if(s.t>=1){s.st='dock';s.t=0;trade()}}else if(s.st=='dock'){s.t+=dt/6;if(s.t>=1){s.st='out';s.t=0}}else{s.t+=dt/7;if(s.t>=1){s.st='away';s.next=MO*3-20}}}
function trade(){const d=G.B[0];let v=0,L=[];const f=(G.trait=='trader'?1.12:1)*(G.B.some(b=>b.k=='lighthouse'&&b.done&&staffN(b))?1.04:1)*(G.dec.taxes?.85:1)*(.8+.2*Math.min(1,staffN(d)/2));for(const g in d.stock){const q=d.stock[g];if(q<.5)continue;const m=q*G.price[g]*f;v+=m;L.push(Math.round(q)+' '+GOODS[g].n.toLowerCase());if(g=='rum'||g=='cigars')G.luxury+=m;d.stock[g]=0}
 if(v>0){v=Math.round(v);earn(v);G.yr.exportv+=v;G.exportsTot+=v;hooks.sfx('coin');say('The freighter paid $'+v.toLocaleString('en')+' for '+L.join(', ')+'.','money',[d.x+2,d.y+2])}else say('The freighter left empty. Nothing was waiting on the quay.','bad',[d.x+2,d.y+2]);
 // newcomers
 const im=G.B.find(b=>b.k=='customs'&&b.done&&staffN(b)),imode=im?im.mode||0:0;if(!G.dec.closed&&imode!=2&&G.P.length<400){const open=G.B.reduce((s,b)=>s+(b.done&&!BLD[b.k].edu?Math.max(0,b.open-staffN(b)):0),0);let k=cl(Math.floor((G.m.sat-38)/9+open*.34-G.m.unemp*.12-Math.max(0,G.m.homeless/G.P.length-.15)*11+R()*1.5),0,9);if(imode==1)k=Math.ceil(k*.4);for(let i=0;i<k;i++)spawn(d.x-1,d.y+2,{age:17+R()*22,edu:imode==1?(R()<.15?2:1):R()<.02?2:R()<.14?1:0});if(k){G.arrived+=k;say(k==1?'One newcomer came down the gangway.':k+' newcomers came down the gangway.','',[d.x,d.y+2])}}
 guests()}
function guests(){const d=G.B[0];const al=allure();for(const b of G.B){const r=BLD[b.k].rooms;if(!r||!b.done||b.dmg||!staffN(b))continue;const have=G.T.filter(p=>p.home==b.id).length,want=Math.round(r*al/100*Math.min(1,staffN(b)/BLD[b.k].jobs+.2));for(let i=have;i<want;i++){const p=spawn(d.x-1,d.y+2,{});G.P.pop();G._pm=null;p.tour=1;p.home=b.id;p.until=G.month+2+(R()*4|0);G.T.push(p);go(p,b,'rest')}}}
function expert(n,l=1){for(let i=0;i<n;i++)spawn(G.B[0].x-1,G.B[0].y+2,{age:26+R()*20,edu:l})}
function hire(k){const un=G.P.filter(p=>!p.job&&!p.jail&&p.age>=16&&!old(p));if(!un.length)return;const op=G.B.filter(b=>b.done&&!b.dmg&&BLD[b.k].jobs&&staffN(b)<b.open);if(!op.length)return;
 for(let i=0;i<k&&un.length;i++){const p=un.splice(R()*un.length|0,1)[0];let r=null,bs=-1e9;for(const b of op){const d=BLD[b.k];if(staffN(b)>=b.open||(d.edu||0)>(p.edu||0))continue;const s=b.wage*1.2-dist(p,b)*.12-staffN(b)/d.jobs*7+(d.edu||0)*8+(b.k=='depot'||b.k=='yard'||b.k=='farm'?2:0);if(s>bs){bs=s;r=b}}if(r){p.job=r.id;r.staff.push(p.id);if(p.st=='idle')p.tm=0}}}
function fire(p){const b=p.job&&B(p.job);if(b)b.staff=b.staff.filter(i=>i!=p.id);p.job=0}
function setOpen(b,n){b.open=cl(n,0,BLD[b.k].jobs);while(b.staff.length>b.open){const p=P(b.staff[b.staff.length-1]);if(p){fire(p);free(p)}else b.staff.pop()}}
function leave(p){if(p.sp){const q=P(p.sp);if(q)q.sp=0}fire(p);free(p);p.gone=1;G.P=G.P.filter(q=>q!=p);G._pm=null}
function homes(){const cap={};for(const b of G.B){const c=BLD[b.k].cap;if(c&&BLD[b.k].q&&!BLD[b.k].svc&&b.done&&!b.dmg)cap[b.id]=c}for(const p of G.P){if(p.home&&cap[p.home]==null)p.home=0;if(p.home)cap[p.home]--}
 for(const p of G.P){const h=p.home&&B(p.home),cq=h?BLD[h.k].q:0;const rich=p.edu&&h?.k!='villa'&&(p.job&&B(p.job)?.wage>=12);if(cq>=60&&!rich)continue;let r=null,bs=cq+8;for(const b of G.B)if(cap[b.id]>0&&b.k!='shack'&&(b.k!='villa'||rich)){const j=p.job&&B(p.job),s=BLD[b.k].q-(j?dist(s2p(j),b)*.45:0)-(b.rent==2?10:0);if(s>bs){bs=s;r=b}}if(r){if(h&&cap[h.id]!=null)cap[h.id]++;p.home=r.id;cap[r.id]--}else if(!h){const s=G.B.find(b=>b.k=='shack'&&cap[b.id]>0);if(s){p.home=s.id;cap[s.id]--}}}
 for(const b of G.B.filter(b=>b.k=='shack'))if(!G.P.some(p=>p.home==b.id)&&G.month-b.since>3)demolish(b)}
// ---- electricity: stations light a circle, pylons inside a lit circle light another; stations feed a limited number of buildings
const GRID={cov:new Uint8Array(NN),links:[]};
function grid(){const st=G.B.filter(b=>b.k=='power'&&b.done&&!b.dmg&&staffN(b)),py=G.B.filter(b=>b.k=='pylon'&&b.done&&!b.dmg),lit=[...st],left=new Set(py);GRID.cov.fill(0);GRID.links=[];const mid=b=>[b.x+b.n/2,b.y+b.n/2];
 for(let i=0;i<lit.length;i++){const[a,c]=mid(lit[i]),R0=BLD[lit[i].k].reach;for(let y=Math.max(0,c-R0|0);y<Math.min(N,c+R0+1);y++)for(let x=Math.max(0,a-R0|0);x<Math.min(N,a+R0+1);x++)if(Math.hypot(x+.5-a,y+.5-c)<=R0)GRID.cov[idx(x,y)]=1;for(const q of left){const[u,v]=mid(q);if(Math.hypot(u-a,v-c)<=R0){left.delete(q);lit.push(q);GRID.links.push([lit[i],q])}}}
 let cap=st.reduce((s,b)=>s+Math.ceil(BLD.power.feeds*staffN(b)/BLD.power.jobs),0);GRID.cap=cap;GRID.use=0;for(const b of G.B)if(BLD[b.k].pw){const[a,c]=mid(b);b.lit=!!GRID.cov[idx(a|0,c|0)];if(b.done)GRID.use++;b.on=!!(b.done&&b.lit&&cap-->0)}}
const jail=(p,m)=>{const c=G.B.find(b=>b.k=='prison'&&b.done&&!b.dmg&&staffN(b));if(!c||G.P.filter(q=>q.jail).length>=10)return false;fire(p);free(p);p.jail=G.month+m;p.st='in';p.in=c.id;p.act='jail';c.here++;return true},unjail=p=>{p.jail=0;free(p)};
const beautyAt=(x,y)=>{let s=0;for(const b of G.B){const v=BLD[b.k].beauty;if(v&&b.done){const d=Math.max(Math.abs(b.x+b.n/2-x),Math.abs(b.y+b.n/2-y));if(d<8)s+=v*(1-d/8)}}for(let j=-3;j<=3;j++)for(let i=-3;i<=3;i++)if(inb((x|0)+i,(y|0)+j)&&G.tree[idx((x|0)+i,(y|0)+j)])s+=.55;return s};
function metrics(){const m=G.m,A=G.P,n=A.length||1,ad=A.filter(p=>p.age>=16&&!old(p)),av=k=>A.reduce((s,p)=>s+p.nd[k],0)/n;let wT=0,wN=0,sold=0,pol=0,solN=0,polN=0,bs=0,bn=0,fb=0,cap=0;
 for(const b of G.B){const d=BLD[b.k];wT+=b.wage*staffN(b);wN+=staffN(b);if(!b.done)continue;if(d.pol&&!b.dmg)pol+=d.pol*(d.in?Math.min(1,(b.busy||0)):1);if(b.k=='garrison')solN+=staffN(b);if(b.k=='police')polN+=staffN(b);if(d.svc=='fun')fb++;if(d.cap&&!d.svc){b.bt=beautyAt(b.x+b.n/2,b.y+b.n/2);bs+=b.bt;bn++;if(b.k!='shack')cap+=d.cap}}
 m.pop=A.length;m.adults=ad.length;m.kids=A.filter(kid).length;m.wage=wN?wT/wN:8;m.wages=wT;m.unemp=ad.length?100*ad.filter(p=>!p.job).length/ad.length:0;m.pol=pol*1.6;m.sol=solN;m.police=polN;m.funB=fb;m.beauty=cl(28+(bn?bs/bn:0)*1.5+(G.dec.clean?9:0),0,100);m.beds=cap;m.homeless=A.filter(p=>!p.home||B(p.home)?.k=='shack').length;
 m.food=av('food');m.faith=av('faith');m.fun=av('fun');m.health=av('health');m.edu=ad.length?100*ad.filter(p=>p.edu).length/ad.length:0;
 const pr=G.B.find(b=>b.k=='press'&&b.done&&staffN(b)),pm=pr?pr.mode||0:-1,inJ=A.filter(p=>p.jail).length,cas=G.B.filter(b=>b.k=='casino'&&b.done&&staffN(b)).length;const lib=G.liberty-(G.dec.curfew?22:0)-(G.dec.martial?38:0)+(pm==0?12:pm==2?-13:0)-inJ*1.2-cl((solN+polN)/n*120,0,18);m.liberty=cl(lib,0,100);
 m.crime=cl(16+m.unemp*.45+(52-(m.sat||50))*.4+n*.045+G.crimeMod-polN*850/(n+60)-(G.dec.curfew?16:0)-(G.dec.martial?22:0)+cas*5-(inJ?5+inJ:0),0,100);
 let sh=0,sj=0,ss=0;for(const p of A){const h=p.home&&B(p.home),j=p.job&&B(p.job);const q=h?cl(BLD[h.k].q+(h.bt||0)*.8-(h.rent==2?9:h.rent==0?-6:0),0,100):4;const jw=kid(p)?58:old(p)?(G.dec.pension?84:56):j?cl(52+(j.wage-(p.edu&&BLD[j.k].edu?BLD[j.k].edu==2?21:14:m.wage*.35+5+G.month/60))*4.5,5,100):14;
  p.f1={food:p.nd.food,home:q,faith:p.nd.faith,fun:p.nd.fun,health:p.nd.health,job:jw,safe:100-m.crime,free:m.liberty};const f=p.f1,L=FAC[p.lean].k;const w={food:2,home:1.7,faith:L=='parish'?1.6:.7,fun:1,health:1,job:1.5,safe:.8,free:L=='lamplight'?1.4:.7};let a=0,c=0;for(const k in w){a+=f[k]*w[k];c+=w[k]}
  const t=cl(a/c+G.mood*.5+(m.beauty-40)*.07+3,0,100);p.sat+=(t-p.sat)*.4;p.resp=cl(p.sat*.62+G.fac[p.lean].a*.38+(p.warm||0)+G.mood*.2+(G.B.some(b=>b.k=='radio'&&staffN(b))?5:0)+(G.trait=='teacher'?3:0)+[0,4,8][Math.max(0,pm)]+4-Math.min(9,G.month/28),0,100);sh+=q;sj+=jw;ss+=p.sat}
 m.home=sh/n;m.job=sj/n;m.sat=ss/n;m.poll=ad.length?100*A.filter(p=>p.age>=16&&p.resp>=50).length/A.filter(p=>p.age>=16).length:50;
 const ex=Math.max(G.lastYr.exportv,G.yr.exportv),count=k=>G.B.filter(b=>b.k==k&&b.done).length,sw=G.B.filter(b=>b.k=='garrison'),T={growers:m.food*.5+m.home*.5+6,harbour:28+Math.min(46,ex/n*1.15)+(count('hotel')+count('distillery')+count('cigar'))*5+(G.dec.taxes?14:0),parish:m.faith*1.05+(count('church')?6:-6)-cas*9+(G.dec.sunday?12:0),garrison:32+Math.min(40,solN*(G.trait=='officer'?10:6))+(sw.length?(sw[0].wage-11)*2.5:0),lamplight:m.liberty*.5+Math.min(50,m.edu*.9+count('school')*14+count('college')*16)-(G.dec.martial?20:0),mangrove:66-m.pol*.75+(m.beauty-40)*.5-Math.min(14,G.cut*.03)+(G.dec.forest?16:0)+(count('botanic')?9:0)+(G.dec.clean?5:0)};
 T.harbour+=(count('bank')+count('joinery')+count('cannery')+count('smithy')+count('airstrip')+count('casino'))*4
 G.fac.forEach(f=>{f.a+=(cl(T[f.k]+f.bonus,0,100)-f.a)*.35});for(const f of G.fac)f.n=A.filter(p=>FAC[p.lean].k==f.k&&p.age>=16).length}
function monthlyJobs(){homes();hire(99)}
function monthly(){const g=G;let up=0,rent=0;for(const b of g.B){up+=(BLD[b.k].up||0)*(b.done?1+g.month/320:0);const r=BLD[b.k].rent;if(r&&b.done)rent+=r*b.rent*g.P.filter(p=>p.home==b.id&&!kid(p)).length;for(const q in b.stock)if(GOODS[q].food&&b.stock[q]>30)b.stock[q]*=.97}
 let gu=0;for(const p of g.T){const b=B(p.home);if(b)gu+=BLD[b.k].rate*(.7+allure()/160)}
 const wages=g.B.reduce((s,b)=>s+b.wage*staffN(b),0);spend(wages+up+(g.dec.bread?g.P.length*2:0)+(g.dec.literacy?70:0)+(g.dec.curfew?30:0)+(g.dec.clean?60:0)+(g.dec.pension?4*g.P.filter(old).length:0));earn(rent+gu);g.m.guest=gu;g.m.rent=rent;g.m.up=up;
 const bk=g.B.some(b=>b.k=='bank'&&b.done&&staffN(b));if(bk&&g.money>0){g.m.interest=Math.min(320,g.money*.0025);earn(g.m.interest)}else g.m.interest=0;
 if(g.loan>0){const v=Math.min(g.loan,60);g.loan-=v;spend(v+12)}
 if(g.adv>0)g.adv--;if(g.strike>0&&--g.strike==0)say('The strike is over. People are back at work.','good');if(airOn())guests();
 if(g.dec.martial&&!g.B.some(b=>b.k=='garrison'&&b.done&&staffN(b))){g.dec.martial=false;say('With no soldiers to keep it, martial law has lapsed.','bad')}
 // couples, prisoners
 const one=g.P.filter(p=>!p.sp&&!p.jail&&p.age>=18&&p.age<62);for(const p of one)if(!p.sp&&R()<.02){const q=one.find(q=>q!=p&&!q.sp&&q.f!=p.f&&Math.abs(q.age-p.age)<9&&q.nm.split(' ')[1]!=p.nm.split(' ')[1]);if(q){p.sp=q.id;q.sp=p.id;if(q.home)p.home=0}}
 for(const p of g.P)if(p.jail&&(g.month>=p.jail||!B(p.in)||B(p.in).dmg))unjail(p);
 if(g.m.crime>24&&g.m.police>0&&R()<.3){const c=g.P.filter(p=>!p.jail&&p.age>=16&&!p.job);if(c.length){const p=c.sort((a,b)=>a.sat-b.sat)[0];if(jail(p,14))say(p.nm+' was arrested for theft.','')}}
 // lives
 for(const p of [...g.P]){const was=p.age;p.age+=1/12;if(was<16&&p.age>=16&&p.sch>=1.6)p.edu=1;if(old(p)&&p.job)fire(p);const risk=(p.age>58?Math.pow((p.age-56)/30,3)*.03:.0002)+(p.nd.health<12?.0025:0)+(p.nd.food<2?.02:0);if(R()<risk){if(p.nd.food<2)say(p.nm+' has died of hunger.','bad',[p.x,p.y]);leave(p);continue}
  if(p.f&&p.age>18&&p.age<41&&p.home&&R()<.011*(.4+p.sat/80)&&g.P.length<400&&!p.jail){const c=spawn(p.x,p.y,{age:0,sur:p.nm.split(' ').pop()});c.home=p.home;c.mo=p.id;c.fa=p.sp||0;g.born++}
  if(p.edu==0&&g.dec.literacy&&p.age>=16&&R()<.004)p.edu=1;
  if(p.warm)p.warm*=.97;p.low=p.sat<27?p.low+1:Math.max(0,p.low-1);if(p.low>8&&p.age>=16&&!p.jail&&R()<.09){leave(p);if(R()<.6){g.rebels++;say(p.nm+' has gone up into the hills with a rifle.','bad')}else say(p.nm+' took the boat out and did not come back.','bad')}
  else if(p.job&&R()<.05){const j=B(p.job);if(j&&j.wage<g.m.wage*.75){fire(p);free(p)}}}
 g.fm=g.B.some(b=>b.k=='ministry'&&b.done&&staffN(b));g.mood*=.93;g.crimeMod*=.94;g.liberty+=(62-(g.trait=='officer'?8:0)-g.liberty)*.02;for(const f of g.fac)f.bonus*=.965;for(const k in g.cd)if(g.cd[k]>0)g.cd[k]--;for(const k of['n','e'])g.rel[k]=cl(g.rel[k]+((g.fm?62:50)-g.rel[k])*(g.fm?.03:.012),0,100);
 for(const k in g.price){const b=GOODS[k].p;g.price[k]=cl(g.price[k]+(b-g.price[k])*.05+b*(R()-.5)*.09,b*.55,b*1.7)}
 if(g.drought)g.drought--;
 homes();metrics();
 // regrowth
 let grew=0;for(let t=0;t<26;t++){const x=2+R()*(N-4)|0,y=2+R()*(N-4)|0,i=idx(x,y);if(g.tree[i]&&g.tree[i]<8){const u=x+(R()*3|0)-1,v=y+(R()*3|0)-1,q=idx(u,v);if(walk(u,v)&&!g.tree[q]&&!g.road[q]&&!g.field[q]&&!g.ore[q]&&hAt(u+.5,v+.5)>.12&&R()<.3){g.tree[q]=g.tree[i];grew=1}}}if(grew)hooks.static();
 g.hist.push([Math.round(g.money),g.P.length,Math.round(g.m.sat),Math.round(g.m.poll)]);if(g.hist.length>260)g.hist.shift();
 if(g.month%12==0){g.lastYr=g.yr;g.yr={inc:0,exp:0,exportv:0};const a=Math.round((g.rel.n*13+g.rel.e*13)*(g.fm?1.25:1));earn(a);say('Foreign aid arrived: $'+a.toLocaleString('en')+'.','money');for(const k of['n','e'])if(g.rel[k]<12)say('The '+(k=='n'?'Northern Union':'Eastern Bloc')+' has a gunboat on the horizon. Improve relations.','bad')}
 if(g.money<(bk?-14000:-4000)&&!g.debt){g.debt=1;hooks.ask({t:'The bank has written',o:'gent',x:'The island owes more than it can carry. The bank will cut every wage by a fifth until the books recover.',opt:[['Understood',()=>{for(const b of G.B)b.wage=Math.max(2,+(b.wage*.8).toFixed(1))},'']]})}if(g.money>0)g.debt=0;
 politics();hooks.month&&hooks.month()}
function politics(){const g=G,mo=g.month%12,y=year();
 unrest(g);if(g.over)return;
 // elections every fourth year, announced in March, held in September
 if((y-1952)%4==3&&mo==2&&g.dec.martial)say('This would have been an election year.','bad');
 if((y-1952)%4==3&&mo==2&&!g.dec.martial){judge(g);g.elect={m:g.month+6};hooks.ask({t:'An election is due',o:'woman2',x:`The vote is set for September. Today ${Math.round(g.m.poll)}% would vote for you.`,opt:[['Announce it',()=>{G.elect.mode='fair';G.liberty+=3;speech()},'Posters are up by nightfall.'],['Announce it, and arrange the count',()=>{G.elect.mode='rig';G.liberty-=9;fac('lamplight',-12);speech()},'The ballot boxes will be delivered with some ballots in them.'],['Cancel it',()=>{G.elect=null;G.liberty-=18;mood(-9);for(const p of G.P)p.warm=(p.warm||0)-9;fac('lamplight',-20);if(R()<.7){G.rebels+=2}},'There will be no election. Two men were seen buying rope and boots.']]})}
 if(g.elect&&g.month>=g.elect.m){const v=g.P.filter(p=>p.age>=16&&!p.jail);let yes=v.filter(p=>p.resp+(R()-.5)*8>=50).length,pc=100*yes/(v.length||1);const rig=g.elect.mode=='rig';if(rig)pc=Math.min(97,pc+17);g.elect=null;const s=Math.round(pc);if(pc>=50){g.terms++;mood(5);hooks.ask({t:'You have won',o:'woman',x:`${s}% of the island voted for you${rig?', including several people who had been dead since spring':''}. Four more years.`,opt:[['Wave from the balcony',()=>{},'']]});hooks.sfx('fanfare')}else return end(false,'Voted out',`Only ${s}% voted for you. Your successor has kindly allowed you to keep the hat.`)}
 if(!g.elect&&(y-1952)%4==3&&mo>2)0;
 // rebels
 const def=g.m.sol*(g.trait=='officer'?3:1.5)+g.m.police*.8;
 if(g.rebels>=3&&g.month>g.raidAt){g.raidAt=g.month+7+(R()*8|0);if(g.rebels>7+g.m.pop*.09&&def<g.rebels*.5)return end(false,'Overthrown','The rebels came down the main road at breakfast, and nobody stood in the way. You left by the kitchen.');
  if(def*(.6+R()*.8)>g.rebels){const k=Math.min(g.rebels,1+(R()*3|0));g.rebels-=k;say('Rebels tried the road at night. The garrison turned them back.','good');fac('garrison',5)}else{const c=g.B.filter(b=>b.done&&!b.dmg&&!['palace','dock','shack','garden','statue'].includes(b.k));const b=pick(c);if(b){hurt(b);say('Rebels raided the '+BLD[b.k].name.toLowerCase()+'. It needs repairs.','bad',[b.x+b.n/2,b.y+b.n/2])}if(R()<.5)g.rebels--}}
 // faction petitions
 for(const f of g.fac)if(f.req){const r=f.req,d=FAC.find(x=>x.k==f.k);if(r.test&&REQ[r.i].ok(g,r)){fac(f.k,24);mood(3);say(d.who+' thanks you: '+r.s+'.','good');f.req=null}else if(g.month>r.by){fac(f.k,-16);say(d.who+' has given up waiting: '+r.s+'.','bad');f.req=null}}
 if(g.month>=g.reqAt&&!g.fac.some(f=>f.req&&g.fac.filter(q=>q.req).length>1)){g.reqAt=g.month+9+(R()*6|0);const c=REQ.map((r,i)=>[r,i]).filter(([r])=>!r.ok(g,{b0:cnt(r.b)})&&(!r.when||r.when(g))&&!g.fac.find(f=>f.k==r.f).req);if(c.length){const[r,i]=pick(c.slice(0,5)),f=g.fac.find(f=>f.k==r.f),d=FAC.find(x=>x.k==r.f);hooks.ask({t:d.who+' would like a word',o:d.o,x:r.x,opt:[['You have my word (two years)',()=>{f.req={i,s:r.s,by:G.month+24,test:1,b0:cnt(r.b)}},''],['Not at present',()=>fac(r.f,-7),'']]});return}}
 if(g.month>=g.evAt){g.evAt=g.month+8+(R()*7|0);const seen=g.seen||(g.seen=[]);let c=EVENTS.filter(e=>!seen.includes(e.k));if(!c.length){g.seen=[];c=EVENTS}const r=R();
  if(r<.13&&g.month>20&&mo>5&&mo<10){const n=(g.B.some(b=>b.k=='lighthouse'&&b.done)?1:2)+(R()*2|0);const c=g.B.filter(b=>b.done&&!b.dmg&&!['palace','dock','garden','statue'].includes(b.k));for(let i=0;i<n&&c.length;i++)hurt(c.splice(R()*c.length|0,1)[0]);for(let i=0;i<NN;i++)if(g.tree[i]&&g.tree[i]<8&&R()<.08)g.tree[i]=0;hooks.static();hooks.sfx('storm');say('A hurricane crossed the island. '+n+' buildings need repairs.','bad')}
  else if(r<.22&&g.month>14){g.drought=7;say('The rains have not come. Harvests will be thin for some months.','bad')}
  else{const e=pick(c);seen.push(e.k);hooks.ask({...e,g})}}
 if(!g.won&&!g.over){const s=g.scn;if(s=='years'&&y>=1972)win('Twenty years','You came in on a banana boat and stayed two decades. The island is, on the whole, glad.');if(s=='rum'){if(g.luxury>=60000)win('The rum fortune','Sixty thousand dollars of rum and cigars. There is a cocktail named after you.');else if(y>=1966)end(false,'The buyers moved on','1966 came and the fortune did not. The Harbour Club has other candidates.')}
  if(s=='resort'){if(g.T.length>=45)win('The grand resort','Forty-five sunburnt people cannot be wrong.');else if(y>=1970)end(false,'The season ended','The brochures have been pulped. The other islands were cheaper.')}
  if(s=='hard'&&y>=1962){if(g.loan<=0&&g.money>=0)win('A borrowed island','Ten years, no debts, and the rifles are mostly used for rabbits.');else end(false,'The lenders called','They now own the balcony.')}
  if(s=='garden'){if(g.m.pop>=130&&g.m.sat>=65)win('A good place to live','People write home about it. Then the people at home come too.');else if(y>=1968)end(false,'Time ran out','It was a pleasant island. It could have been a wonderful one.')}}}
// ---- unrest: strikes, plots, gunboats
function unrest(g){const f=k=>g.fac.find(f=>f.k==k).a;
 if(!g.strike&&g.month>(g.strikeAt||16)&&g.m.job<36&&f('growers')<34&&R()<.14){g.strikeAt=g.month+16;hooks.ask({t:'Tools down',o:'woman',x:'Tomasa Quiñones has called a general strike. Nobody will work until someone listens.',opt:[['Raise every wage by 12%',()=>{for(const b of G.B)b.wage=+(b.wage*1.12).toFixed(1);fac('growers',14);mood(3)},'The strike ended before lunch.'],['Wait it out',()=>{G.strike=2;fac('growers',-6)},'The fields are quiet. So is the harbour.'],['Send in the police',()=>{G.liberty-=12;fac('growers',-18);fac('garrison',5);mood(-7);if(R()<.6)G.rebels+=2},'Work resumed. Several people have stopped greeting you.']]})}
 if(g.month>g.coupAt&&g.m.sol>=4&&f('garrison')<22&&R()<.1){g.coupAt=g.month+20;const loyal=g.P.filter(p=>p.job&&B(p.job)?.k=='garrison'&&p.resp>=45).length;hooks.ask({t:'Boots in the corridor',o:'soldier',x:`Major Olmedo is outside with ${g.m.sol} soldiers. ${loyal} of them look uncomfortable about it.`,opt:[['Offer back pay ($2,000)',()=>{spend(2000);fac('garrison',26)},'The Major has remembered an appointment elsewhere.'],['Face them down',()=>{if(R()<.25+loyal/Math.max(1,G.m.sol)*.6){mood(8);fac('garrison',12);say('You talked for an hour. They went home.','good')}else end(false,'Removed by the garrison','They were very polite about the car, the suitcase and the time of the boat.')},'']]})}
 for(const k of['n','e'])if(g.rel[k]<9&&g.month>(g.gunAt||0)){g.gunAt=g.month+18;const w=k=='n'?'Northern Union':'Eastern Bloc';hooks.ask({t:'A gunboat in the bay',o:'gent',x:`The ${w} has anchored a gunboat where the children swim. Its captain has a list of grievances.`,opt:[['Pay for the misunderstanding ($3,000)',()=>{spend(3000);G.rel[k]+=30},'The captain wrote a receipt.'],['Apologise in public',()=>{G.rel[k]+=24;mood(-6);fac('garrison',-10)},'It was a long apology. They asked you to repeat the middle.'],['Row out and invite them to supper',()=>{if(R()<.5){G.rel[k]+=34;mood(6);say('They stayed until dawn and left singing.','good')}else{G.rel[k]+=6;const c=G.B.filter(b=>b.done&&!b.dmg&&!['palace','dock','garden','statue','pylon'].includes(b.k));if(c.length)hurt(pick(c));say('Supper went badly. So did the warning shot.','bad')}},'']]})}}
const VOW={food:'full plates',home:'better homes',job:'better pay',liberty:'more freedom'};
function speech(){hooks.ask({t:'From the balcony',o:'woman2',x:'The square is full. Promise them something. They will hold you to it at the next election.',opt:Object.keys(VOW).map(k=>['I promise '+VOW[k],()=>{G.vow={k,v:G.m[k]};for(const p of G.P)p.warm=(p.warm||0)+(p.f1&&p.f1[k=='liberty'?'free':k]<55?7:3)},'The square roared. Consuelo wrote it down.']).concat([['Promise nothing, wave well',()=>{mood(1)},'A dignified wave.']])})}
function judge(g){const v=g.vow;if(!v)return;const ok=g.m[v.k]>=Math.min(66,v.v+3);for(const p of g.P)p.warm=(p.warm||0)+(ok?7:-5);say(ok?'Four years ago you promised '+VOW[v.k]+'. People remember that you delivered.':'Four years ago you promised '+VOW[v.k]+'. People remember.',ok?'good':'bad');g.vow=null}
function hurt(b){b.dmg=1;for(const id of [...b.staff]){const p=P(id);if(p&&p.in==b.id)free(p)}for(const p of G.P)if(p.in==b.id)free(p);b.here=0}
function repair(b){const c=Math.round(BLD[b.k].cost*.3)+60;if(G.money<c||b.fix)return false;spend(c);b.fix=1;return true}
const cnt=k=>G.B.filter(b=>b.k==k&&b.done).length;
const bReq=(f,b,x,when)=>({f,b,x,when,s:'a new '+BLD[b].name.toLowerCase(),ok:(g,r)=>cnt(b)>(r.b0||0)});
const REQ=[bReq('parish','church','“We are holding mass under a mango tree, Governor. The mangoes fall. Build us a church.”',g=>g.m.pop/(cnt('church')||.5)>60),bReq('growers','tenement','“Families are sleeping three to a hammock. Put up an apartment block.”',g=>g.m.homeless>6),bReq('lamplight','school','“The children can recite the price of sugar and nothing else. We need a school.”',g=>g.m.kids>6),bReq('garrison','garrison','“I command nine men and a dog, sir, and the dog is on leave. Build a proper garrison.”',g=>g.month>18&&cnt('garrison')<2),bReq('harbour','distillery','“We ship cane and buy back rum. It pains me, Governor. Build a distillery.”',g=>g.money>2500),bReq('harbour','hotel','“My cousin abroad would visit if there were anywhere to stay. So would his friends.”',g=>g.money>4500&&g.month>30),
 bReq('lamplight','college','“We teach them to read, Governor, and then there is nothing to read toward. A college.”',g=>g.money>7000&&cnt('school')),bReq('growers','ballpark','“They have been playing in the graveyard. Respectfully, but still. A ball park.”',g=>g.month>24),bReq('harbour','bank','“I keep my savings in a boot. So does everyone. It is becoming a target. A bank.”',g=>g.money>5000&&g.month>40),bReq('garrison','prison','“We caught a thief and had nowhere to put him, so he helped with the search. A prison.”',g=>g.m.crime>20&&g.month>36),bReq('mangrove','botanic','“There are orchids here that have never been introduced to anyone. A botanical garden.”',g=>g.month>36),
 {f:'mangrove',s:'five more flower gardens',b:'garden',x:'“The herons are leaving. Give the island five flower gardens and they may reconsider.”',ok:(g,r)=>cnt('garden')>=(r.b0||0)+5},{f:'growers',s:'more food on the table',b:'market',x:'“Hungry people do not cut cane. Fill the plates: get food satisfaction to 72.”',ok:g=>g.m.food>=72},{f:'lamplight',s:'liberty at 70',b:'radio',x:'“Let the newspaper print what it likes. Bring liberty to 70 and we will print something kind.”',ok:g=>g.m.liberty>=70},bReq('growers','clinic','“My nephew was treated by the vet. He is fine, but he limps on all fours. Build a clinic.”',g=>g.month>8&&g.m.pop/(cnt('clinic')||.5)>70)];
function decree(k){const d=DEC.find(d=>d.k==k);if(d.need&&!G.dec[k]&&!G.B.some(b=>b.k==d.need&&b.done&&staffN(b)))return false;if(d.mo){G.dec[k]=!G.dec[k];if(k=='martial'&&G.dec[k]){G.elect=null;G.rebels+=1}if(k=='curfew')fac('garrison',G.dec[k]?6:-3);say(d.n+(G.dec[k]?' is now in force.':' has been lifted.'));metrics();return true}
 if(G.cd[k]>0||G.money<d.one)return false;spend(d.one);G.cd[k]=d.cd;
 if(k=='carnival'){mood(14);need('fun',40);G.party=G.t+16;hooks.sfx('fanfare');say('Carnival! The drums can be heard out at sea.','good')}
 if(k=='posters'){G.adv=12;say('Your island is on the wall of every travel agent worth the name.','good')}
 if(k=='relief'){const m=G.B.filter(b=>b.k=='market'&&b.done),t=m.length?m:G.B.filter(b=>b.k=='farm').slice(0,2);for(const b of t)addStock(b,'maize',70/t.length);say('Seventy loads of maize came ashore.','good')}
 if(k=='raise'){for(const b of G.B)b.wage=+(b.wage*1.15).toFixed(1);mood(5);say('Every wage on the island has gone up.','good')}if(k=='cut'){for(const b of G.B)b.wage=Math.max(2,+(b.wage*.85).toFixed(1));mood(-9);say('Every wage has been cut. The cantina went quiet, then loud.','bad')}
 if(k=='north'){G.rel.n=cl(G.rel.n+18,0,100);G.rel.e=cl(G.rel.e-10,0,100);say('The Northern ambassador ate three helpings.')}if(k=='east'){G.rel.e=cl(G.rel.e+18,0,100);G.rel.n=cl(G.rel.n-10,0,100);say('You have now seen eleven tractor factories.')}
 if(k=='amnesty'){const n=Math.ceil(G.rebels*.6);G.rebels-=n;expertless(n);fac('garrison',-10);say(n?n+' rebels came down from the hills.':'Nobody was in the hills, but it was a kind thought.','good')}
 if(k=='slush'){G.slush+=1000;fac('lamplight',-4);mood(-1);say('$1,000 has gone on holiday to Geneva.')}metrics();return true}
function expertless(n){for(let i=0;i<n;i++)spawn(G.home.x,G.home.y+2,{})}
const score=()=>Math.round((year()-1952)*60+G.m.pop*8+G.m.sat*14+Math.max(0,G.money)*.02+G.exportsTot*.008+G.slush*.06);
function win(t,x){G.won=true;hooks.over(true,t,x)}
function end(w,t,x){G.over=true;hooks.over(false,t,x);return true}
// ---- saving
function dump(){const g={...G};delete g._pm;g.P=G.P.map(({path,f1,...p})=>p.st=='walk'?{...p,st:'idle',tm:.3,tg:0,act:'',hl:null,cg:null}:p);g.T=G.T.map(({path,...p})=>({...p,st:'idle',in:0,tm:1}));g.H=G.H.map(h=>+h.toFixed(3));return JSON.stringify(g)}
function restore(s){const g=JSON.parse(s);if(g.v!=1)throw 0;G=g;_bm=null;G._pm=null;
 // saves from before the second set of buildings
 for(const k in GOODS)if(!(G.price[k]>0))G.price[k]=GOODS[k].p;for(const k of['loan','adv','strike','coupAt'])G[k]=G[k]||0;for(const b of G.B){b.res={};b.crew=0;b.here=0}grid();for(const p of G.P)if(p.in){const b=B(p.in);if(b)b.here++;else{p.in=0;p.st='idle'}}metrics();return G}
