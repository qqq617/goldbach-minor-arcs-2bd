"use strict";
const assert=require("node:assert/strict");
const gcd=(a,b)=>b?gcd(b,a%b):Math.abs(a);
const mod=(a,b)=>((a%b)+b)%b;
function inv(a,m){let u=0,v=1,r=m,s=mod(a,m);while(s){const q=Math.floor(r/s);[r,s]=[s,r-q*s];[u,v]=[v,u-q*v];}assert.equal(r,1);return mod(u,m); }
let fiber=0,dilate=0,permutations=0,fourColor=0;
for(let w=2;w<=22;w++)for(let q1=1;q1<=20;q1++)for(let d=1;d<=15;d++)if(gcd(w,d)===1){
 const c=w*q1,Q=d*q1,L=c*d;
 for(let x=1;x<c;x++)if(gcd(x,c)===1){
  const th=d*x;
  assert.equal(gcd(th,Q),d);
  assert.equal(gcd(th,w),1);
  for(const p of [31,37].filter(p=>gcd(p,L)===1))
   assert.equal(mod(th*inv(p,L),L),d*mod(x*inv(p,c),c));
  for(const C of [1,2,3,5].filter(C=>gcd(C,w)===1)){
   assert.equal(mod(C*inv(d*x,w),w),mod(C*inv(x,w)*inv(d,w),w));
   fiber++;
  }
 }
}
for(let w=2;w<=40;w++)for(let C=1;C<w;C++)if(gcd(C,w)===1){
 const U=Array.from({length:w-1},(_,k)=>k+1).filter(x=>gcd(x,w)===1), V=new Set(U.map(x=>mod(C*inv(x,w),w)));
 assert.equal(U.length,V.size);permutations++;
}
for(let c=2;c<=30;c++)for(let i=1;i<9;i++)for(let j=1;j<9;j++)for(const p of [11,13])if(gcd(c,p)===1)
for(let x=1;x<c;x++){
 const q=i*j;
 assert(q*x>0&&q*x<q*c);
 assert.equal(mod(q*x*inv(p,q*c),q*c),q*mod(x*inv(p,c),c));dilate++;
}
for(let m=0;m<4;m++)for(let k=0;k<64;k++){
 const z=Array.from({length:4},(_,i)=>(i+3*k)%7-3);
 const atom=(k%3)-1;
 const product=(Z)=>Z.reduce((a,b)=>a*b,1);
 const r=z.slice();r[m]-=atom;
 assert.equal(product(r),product(z)-atom*product(z.filter((_,i)=>i!==m)));fourColor++;
}
let worst=[-Infinity,-Infinity,-Infinity,-Infinity,-Infinity,-Infinity], n=0;
for(const z of [289950,290050])for(const s of [299890,300185])for(const q of [562400,562500]){
 const f=z+s-q,h=z+s+q-1000000,u=99200;
 const v=[-2*f+s-6*u,2*s-5*z+2*q-3*u,-f+s-2*z-3*u,3*s-6*z+q,-6*s+2*h,8*s+5*q-z-5000000];
 worst=worst.map((x,i)=>Math.max(x,v[i]));n++;
}
assert.deepEqual(worst,[-349990,-21980,-604950,-276645,-1494460,-75970]);
console.log({fiber,dilate,permutations,fourColor,corners:n,worstQuarterMicro:worst});
