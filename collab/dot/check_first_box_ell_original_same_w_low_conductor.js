"use strict";
const assert=(b,s)=>{if(!b)throw Error(s)};
const gcd=(a,b)=>{a=Math.abs(a);b=Math.abs(b);while(b)[a,b]=[b,a%b];return a;};
let fiber=0;
for(let w=2;w<250;w++)for(let f=1;f<=w;f++)if(w%f===0)
for(let d=1;d<=w/f;d++)if((w/f)%d===0&&gcd(d,f)===1){
 const t=w/(f*d);
 for(let n=-25;n<=25;n++)if(n!==0)for(const C of [1,3,5,7])if(gcd(w,C)===1){
   assert((C*n%t===0)===(n%t===0),"progression true through C_w");
   if(n%t===0) assert(d*Math.abs(n)*f>=w,"short nonzero progression forces d");
   fiber++;
 }
}
// Fixed denominator 1,000,000: power corner calculations exact.
const extrema=[-Infinity,-Infinity,-Infinity,-Infinity];
for(const z of [289950,290050])for(const sigma of [299890,300185])
for(const q of [562400,562500])for(const g of [0,2750])for(const b of [0,5400]){
  const W=z-g,h=z+q+sigma-1000000;
  const t=[2*h-2*b-2*z-W,2*sigma-4*b-2*z-W,3*h+sigma-2*z-3*W,h+3*sigma-2*b-2*z-3*W];
  t.forEach((x,i)=>extrema[i]=Math.max(extrema[i],x));
}
assert(extrema.join(",")==="-561830,-266730,-683410,-388310","normalized exact corners");
const margins=[extrema[0]+2*(188680+77000),
               extrema[1]+2*127900,extrema[2]+2*336240,extrema[3]+2*188680];
assert(margins.every(x=>x<=-10930),"strict losses");
assert(Math.min(127900,188680,336240-77000)===127900,"fixed easy threshold");
console.log({fiber,extrema,margins});