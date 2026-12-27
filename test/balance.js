// Plays six islands to 1972 with a simple automatic governor and prints how each one went.
// Run: node test/balance.js
const fs=require('fs'),path=require('path'),site=path.join(__dirname,'../site');
const bot=String.raw`
MUTE=true;let asks=0,asked={};hooks.ask=e=>{asks++;(asked[e.t]=(asked[e.t]||0)+1);e.opt[0][1](G)};let res='';hooks.over=(w,t)=>res=t+' '+dateS();
function place(k,crop){const near=G.home;let b=null,bd=1e9;for(let y=2;y<N-5;y++)for(let x=2;x<N-5;x++){const c=canPlace(k,x,y);if(!c.ok)continue;if(BLD[k].pw&&GRID.cap&&!GRID.cov[idx(x+(BLD[k].n>>1),y+(BLD[k].n>>1))])continue;let f=0;for(let j=0;j<BLD[k].n;j++)for(let i=0;i<BLD[k].n;i++)if(G.field[idx(x+i,y+j)])f++;let sp=0;if(k=='farm')sp=11-fieldSpots(x,y,crop).length;const d=Math.hypot(x-near.x,y-near.y)+f*9+sp*3-(crop?soil(crop,x,y)*9:0);if(d<bd){bd=d;b=[x,y]}}if(!b)return 0;G.lastCrop=crop;return build(k,...b).ok}
const order=[['church'],['farm','tobacco'],['cantina'],['market'],['farm','coffee'],['house'],['clinic'],['farm','maize'],['farm','sugar'],['tenement'],['distillery'],['depot'],['ranch'],['farm','tobacco'],['restaurant'],['school'],['cigar'],['tenement'],['police'],['ballpark'],['logging'],['sawmill'],['power'],['joinery'],['wharf'],['press'],['tenement'],['church'],['garrison'],['farm','sugar'],['theatre'],['hotel'],['kiosk'],['tenement'],['clinic'],['cantina'],['farm','maize'],['lighthouse'],['cannery'],['college'],['tenement'],['market'],['bank'],['farm','tobacco'],['depot'],['prison'],['casino'],['tenement'],['mine'],['smithy'],['ministry'],['villa'],['customs'],['botanic'],['airstrip'],['tenement'],['church'],['yard']];
const rows=[];for(const s of [3,77,1234,9,55,421]){newGame({seed:s,scn:'years',trait:'farmer',name:'x'});res='';let i=0;
 for(let m=0;m<242&&!G.over;m++){for(let q=0;q<120;q++)step(.1);const k=order[i];if(k&&G.money>BLD[k[0]].cost+1500&&G.B.filter(b=>!b.done).length<2){place(...k);i++}
 for(const b of G.B)if(b.dmg&&!b.fix)repair(b);
 const eb=G.B.find(b=>b.done&&BLD[b.k].edu&&staffN(b)<BLD[b.k].jobs);if(eb&&m%2==0&&G.money>800){expert(1,BLD[eb.k].edu);spend(350)}
 if(m%60==59||G.over)console.log(s,dateS(),'$'+(G.money|0),'pop',G.m.pop,'sat',G.m.sat|0,'poll',G.m.poll|0,'|fd',G.m.food|0,'hm',G.m.home|0,'fa',G.m.faith|0,'fu',G.m.fun|0,'hl',G.m.health|0,'jb',G.m.job|0,'un',G.m.unemp|0,'cr',G.m.crime|0,'ex',G.lastYr.exportv,'reb',G.rebels,'b',i,'T',G.T.length,'pw',GRID.use+'/'+GRID.cap,'J',G.P.filter(p=>p.jail).length,'sp',G.P.filter(p=>p.sp).length,'edu2',G.P.filter(p=>p.edu==2).length,'food',G.B.reduce((s,b)=>s+foodIn(b),0)|0,'fields',G.B.filter(b=>b.k=='farm').map(b=>b.crop[0]+b.fl.length+'/'+b.staff.length).join(' '),'fac',G.fac.map(f=>f.a|0).join(','))}
 console.log('   ',res)}

console.log(JSON.stringify(asked))
`;
new Function(fs.readFileSync(site+'/data.js','utf8')+fs.readFileSync(site+'/sim.js','utf8')+bot)();
