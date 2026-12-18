"use strict";
const assert=(x,s)=>{if(!x)throw Error(s)};
const gcd=(a,b)=>{a=Math.abs(a);b=Math.abs(b);while(b)[a,b]=[b,a%b];return a};
const mod=(a,m)=>((a%m)+m)%m;
const inv=(a,m)=>{for(let b=0;b<m;b++)if(mod(a*b,m)===1%m)return b;throw Error("nonunit");};
let lifts=0,resonance=0,gates=0;
for(const w of [4,6,9,10,15,18])for(let a=1;a<=17;a++)if(gcd(a,w)===1)for(let q=1;q<=13;q++){
  const c=q*w;
  for(let B=-2*c;B<=2*c;B++) if(gcd(B,c)===1){
    assert(gcd(a*B,a*q)===a&&gcd(a*B,w)===1,"primitive lift");
    for(const p of [23,29,31])if(gcd(a*c,p)===1)
      assert(mod(a*B*inv(a*c,p),p)===mod(B*inv(c,p),p),"same right phase");
    lifts++;
  }
}
for(const w of [4,6,9,10])for(let q=1;q<=8;q++)for(let Q=1;Q<=8;Q++)
for(let B=-2*w*q;B<=2*w*q;B++)if(gcd(B,w*q)===1)
for(let C=-2*w*Q;C<=2*w*Q;C++)if(gcd(C,w*Q)===1){
  const d=B*Q-C*q, v=w*q*Q;
  const z=mod(d,v)===0;
  assert(z===(q===Q&&mod(B-C,w*q)===0),"zero carrier and signed replay");
  resonance++;
}
for(let a=1;a<=59;a++)for(const labels of [[11,13,17,19],[13,17,19,23]]){
  const cuts=labels.map(p=>Number(a%p===0));
  assert(cuts.reduce((s,c)=>s+c,0)<=1,"unique marked slot");
  const weights=[3,-2,-5,7];
  const ext=weights.reduce((t,n)=>t*n,1), actual=weights.reduce((t,n,i)=>t*n*(1-cuts[i]),1);
  assert(actual===ext-ext*cuts.reduce((s,c)=>s+c,0),"exact forbidden signed input");
  gates++;
}
let ex=-Infinity,left=-Infinity,g1=-Infinity,g2=-Infinity,sp=-Infinity,ac=-Infinity;
for(const z of [.28995,.29005])for(const s of [.29989,.300185])for(const qp of [.5624,.5625]){
 const H=z+qp+s-1,F=z-qp+s,W=z-.00275,K=s/2,b=.0054;
 ex=Math.max(ex,H+z/2-z-F/2);
 left=Math.max(left,s+F-2*W);
 g1=Math.max(g1,s-K-.154);
 g2=Math.max(g2,s+b+2*.00275-2*z);
 sp=Math.max(sp,s-2*(s-b)-K);
 ac=Math.max(ac,s+H-W-2*(s-b));
}
assert(ex<-.0054&&left<0&&g1<0&&g2<0&&sp<0&&ac<0,"all true powers");
console.log({lifts,resonance,gates,ex,left,g1,g2,sp,ac});