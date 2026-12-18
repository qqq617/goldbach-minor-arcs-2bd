"use strict";
const md=(x,m)=>((x%m)+m)%m;
function inv(x,m) {
  let a=m,b=md(x,m),s=0,t=1;
  while(b){const q=Math.floor(a/b);[a,b]=[b,a-q*b];[s,t]=[t,s-q*t];}
  if(a!==1)throw Error("nonunit");
  return md(s,m);
}
function ck(ok,label){if(!ok)throw Error(label);}
let seed=90928317;
function rn(n){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return (seed>>>8)%n;}
const primes=[17,19,23,29,31,37,41,43];
let phase=[0,0],period=[0,0],integerNorm=[0,0],withNonunitNext=[0,0];
function calc(w,qs,weights,L,eps) {
  let x=0,y=0;
  for(let i=0;i<qs.length;i++){
    const v=-2*Math.PI*md(eps*w*qs[i],L)/L;
    const [u,t]=weights[i];
    x+=u*Math.cos(v)-t*Math.sin(v);y+=u*Math.sin(v)+t*Math.cos(v);
  }
  return x*x+y*y;
}
for(let t=0;t<144;t++){
  const ps=primes.slice(),[r,p,t1,t2]=Array.from({length:4},()=>ps.splice(rn(ps.length),1)[0]);
  const P=p*t2,eps=rn(2)?1:-1,amp=4+rn(3),
        ks=Array.from({length:2*amp+1},(_,k)=>k-amp).filter(k=>k!==0 && rn(7)!==1);
  const wt=ks.map(k=>[(13+md(k,3))/13,(12-rn(15))/12]);
  for(const q of [p,t2,r,t1]){
    const inP=(q===p||q===t2), group=inP?0:1,L=inP?P/q:P;
    const native=ks.map(k=>inv(k,P));
    const target=ks.map(k=>inP?inv(k,L):md(q*inv(k,P),P));
    ck(new Set(target).size===ks.length,"signed short inverse atoms distinct");
    let En=0;
    for(let w=0;w<L;w++){
      En+=calc(w,target,wt,L,eps);
      for(let i=0;i<ks.length;i++){
        ck(md(q*w*native[i]-(P/L)*w*target[i],P)===0,
           "literal marked phase at the correct prime or product period");
        phase[group]++;
      }
      if(w>0&&w%q===0)withNonunitNext[group]++;
    }
    const X=L*wt.reduce((s,[a,b])=>s+a*a+b*b,0);
    ck(Math.abs(En-X)<1e-8*(1+X),"positive full period Parseval");
    period[group]++;
    for(const M of [1,Math.floor(L/3),L-1,L+3,2*L+11]){
      const a=1+rn(L),nM=Math.ceil(M/L);
      for(const mark of [false,true]){
        let seen=0;
        for(let w=a;w<a+M;w++){
          if(mark&&(w%3===0||w%5===0))continue;
          seen+=calc(w,target,wt,L,eps);
        }
        ck(seen<=nM*X+1e-8*(1+X),"positive k norm for incomplete span and counting mask");
        integerNorm[group]++;
      }
    }
  }
}
const den=16000000;
const corner=[];
for(const sig of [147645,147655])for(const g of [27200,28250]){
  const s=16*sig,d=16*g,thetaHalf=den*7/128;
  const p=5*s/2-den/2+thetaHalf-d/2;
  const r=3*s-den/2+thetaHalf-d;
  const pWeak=3*s-den/2+thetaHalf-d/2;
  const prod=2*d-2*s,seedRad=8*s-den;
  ck(p<0&&r<0&&pWeak<0&&prod<0&&seedRad>0,"strict spectral corners");
  corner.push({sig,g,p,r,pWeak,prod,seedRad});
}
const vals=["p","r","pWeak","prod","seedRad"];
const max=Object.fromEntries(vals.map(key=>[key,Math.max(...corner.map(v=>v[key]))]));
ck(max.p===-1436400 && max.r===-472760 && max.pWeak===-255160,
   "exact Maaß exponent maxima");
ck(withNonunitNext.every(x=>x>0),"marked valuation above one exercised");
console.log({phase,period,integerNorm,withNonunitNext,corner,max,den});
