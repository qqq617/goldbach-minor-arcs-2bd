"use strict";
const assert=require("node:assert/strict");
const gcd=(a,b)=>b?gcd(b,a%b):Math.abs(a);
const mod=(a,b)=>((a%b)+b)%b;
const inv=(a,m)=>{for(let j=0;j<m;j++)if(mod(j*a,m)===mod(1,m))return j;throw Error("nonunit");};
let crt=0,inject=0,cross=0,overlap=0,n=0;
for(const P of [35,55,65]){
 const Rs=[77,143,187,221].filter(R=>gcd(R,P)===1);
 for(let s=1;s<P;s++)if(gcd(s,P)===1){
  const m=new Map();
  for(const R of Rs)for(let q=1;q<P;q++)if(gcd(q,P*R)===1){
   const eta=mod(s*inv(q,P),P),lam=(q*eta-s)/P;
   assert.equal(lam,Math.floor(lam));
   const k0=-Math.floor(R*eta/P);
   for(let j=-11;j<=11;j++){
    const k=k0+j,h=R*eta+P*k,t=R*lam+q*k;
    assert.equal(q*h,R*s+P*t);
    assert.equal(mod(q*eta,P),s);assert.equal(mod(q*k,R),mod(t,R));
    crt++;
    if(gcd(t,R)!==1)continue;
    assert(gcd(h,P*R)===1);
    const kkey=h+"/"+(P*R);
    const old=m.get(kkey);
    if(old)assert.equal(old,[R,q,t].join(","));
    m.set(kkey,[R,q,t].join(","));inject++;
    for(const w of [2,3,4,8,9,19])if(gcd(w,P*R)===1)
     for(let h2=h-w;h2<=h+w;h2+=2*w){
      assert(h!==h2);assert.equal(mod(h*inv(P*R,w),w),mod(h2*inv(P*R,w),w));cross++;
     }
   }
  }
 }
}
for(const P of [35,55])for(const [R,T] of [[143,221],[187,209]])if(gcd(P*R*T,1)===1&&gcd(P,R*T)===1)
for(let q=2;q<15;q++)if(gcd(q,P*R*T)===1)
for(let s=1;s<P;s++)if(gcd(s,P)===1)
for(let t=1;t<3*q;t++)for(let t1=1;t1<3*q;t1++)if(gcd(t,R)===1&&gcd(t1,T)===1&&(R*s+P*t)%q===0&&(T*s+P*t1)%q===0){
 const D=t*T-t1*R,h=(R*s+P*t)/q,h1=(T*s+P*t1)/q;
 assert(D!==0);assert.equal(mod(D,q),0);assert.equal(q*(T*h-R*h1),P*D);
 assert.equal(mod(s+P*t*inv(R,q),q),0);overlap++;
}
let a=-Infinity,b=-Infinity,c=-Infinity;
for(const z of [289950,290050])for(const s of [299890,300185])for(const q of [562400,562500]){
 a=Math.max(a,s+3*q-z-2000000);
 b=Math.max(b,z+4*s+4*q-4000000);c=Math.max(c,4*s+3*q-3000000);n++;
}
assert.equal(a,-302265);assert.equal(b,-259210);assert.equal(c,-111760);
console.log({crt,inject,cross,overlap,corners:n,diagonalHalfMicro:a,modularCrossHalfMicro:b,overlapHalfMicro:c});
