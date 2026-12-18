"use strict";
const den=10000000, smin=1476450,smax=1476550,gmin=272000,gmax=282500;
const delta=250, real=22000, loOne=615000,loBoth=65000,hi=740000;
let count=0,worst1=-Infinity,worst2=-Infinity,xCap=-Infinity,y1=Infinity,y2=Infinity,n4=-Infinity;
for(const s of [smin,smax])for(const g of [gmin,gmax])for(const k of [1,2]){
 for(const b of [k===1?loOne:loBoth,hi]){
  const E=7*s/2-den/2-g/2-b+real+(k===1?546875:0);
  if(E>=0)throw Error("corner not strict");
  if(k===1){worst1=Math.max(worst1,E);y1=Math.min(y1,7*s-den/2-delta);}
  else {worst2=Math.max(worst2,E);y2=Math.min(y2,12*s-den);}
  xCap=Math.max(xCap,2*b+g+2*s+1500);
  n4=Math.max(n4,2*g-s+4500);
  count++;
 }
}
if(worst1!==-14200||worst2!==-11075||xCap!==4717100||y1!==5334900||y2!==7717400||n4!==-906950)
  throw Error("numerical ledger");
if(20000+125+125+1125+250+125+250!==22000)throw Error("derivative ledger");
function v(n,p){let a=0;while(n%p===0){a++;n/=p;}return a;}
const R1=7,R2=11,P1=13,P2=17, base=R1*R2*P1*P2;
let lv=0,checks=0;
for(const d of [1,2,3,5,6,10,15,30])for(const w of [R1,R2,R1*R2]){
 const q=base*d*w;
 for(let dc=1;dc<=d;dc++)if(d%dc===0){
  const qp=base*dc*w;
  if(q%qp||v(qp,P1)!==1||v(qp,P2)!==1||v(qp,R1)!==(w%R1===0?2:1)||v(qp,R2)!==(w%R2===0?2:1))throw Error("primitive level phase");
  for(let c=1;c*c<=qp;c++)if(qp%(c*c)===0){if(c%P1===0||c%P2===0)throw Error("continuous conductor power");checks++;}
  lv++;
 }
}
console.log(JSON.stringify({corners:count,worst1,worst2,xCap,y1,y2,n4,den,levels:lv,continuousConductorChecks:checks}));