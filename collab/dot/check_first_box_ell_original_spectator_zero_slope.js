"use strict";
const assert=require("node:assert/strict");
const gcd=(a,b)=>b?gcd(b,a%b):Math.abs(a);
function mu(a){let s=1;for(let p=2;p*p<=a;p++)if(a%p===0){a/=p;s=-s;if(a%p===0)return 0;}return a>1?-s:s;}
let ramanujan=0,gates=0,n=0;
for(let w=2;w<=90;w++)for(let v=-200;v<=200;v++)if(v){
 let c=0;for(let d=1;d<=w;d++)if(w%d===0&&v%d===0)c+=d*mu(w/d);
 assert(Math.abs(c)<=gcd(w,Math.abs(v)));ramanujan++;
}
for(const P of [13,17])for(const R of [35,77])for(const T of [55,91])for(let w=2;w<29;w++)if(gcd(w,P*R*T)===1)
for(let s=1;s<P;s++)for(let t=-20;t<=20;t++)for(let t1=-20;t1<=20;t1++)if(gcd(Math.abs(t),R)===1&&gcd(Math.abs(t1),T)===1){
 const ell=R*s+P*t,ell1=T*s+P*t1,D=t*T-t1*R;
 if(ell%w===0&&ell1%w===0){assert(D!==0);assert.equal(D%w,0);assert.equal((s*R+P*t)%w,0);gates++;}
}
let a=-Infinity,b=-Infinity;
for(const z of [289950,290050])for(const s of [299890,300185])for(const q of [562400,562500]){
 a=Math.max(a,6*s+4*q-4000000);b=Math.max(b,4*s+4*q-4000000);n++;
}
assert.equal(a,51110);assert.equal(a-62100,-10990);assert.equal(a-287200,-236090);assert.equal(b,-549260);
console.log({ramanujan,gates,corners:n,distinctThresholdHalfMicro:a-62100,smallGHalfMicro:a-287200,sameRHalfMicro:b});
