"use strict";
const assert=require("node:assert/strict");
const gcd=(a,b)=>b?gcd(b,a%b):Math.abs(a);
const mod=(a,b)=>((a%b)+b)%b;
function inv(a,m){let r=m,s=mod(a,m),u=0,v=1;while(s){const q=Math.floor(r/s);[r,s]=[s,r-q*s];[u,v]=[v,u-q*v];}assert.equal(r,1);return mod(u,m);}
let ctest=0,div=0,gauss=0,corners=0;
for(const P of [11,13])for(const R of [17,19])for(let w=2;w<16;w++)for(let q=1;q<15;q++)if(gcd(P*R,w*q)===1){
 const c=q*w;
 for(let s=1;s<P;s++)for(let v=0;v<w;v++)for(let B=-5;B<=5;B++){
  const t0=R*(q*v-s*inv(P,c));
  const a=mod(-B*inv(c,R),R),j=(B+a*c)/R;
  assert.equal(j,Math.floor(j));
  assert.equal(mod(j*t0*P+B*s,c*P),mod(B*v*q*P+B*s*inv(c,P)*c,c*P));ctest++;
  if(gcd(B,w)===1){const d=gcd(Math.abs(B),q),Bp=B/d,qp=q/d;
   assert.equal(gcd(Bp,qp*w),1);assert.equal(gcd(d,w),1);
   assert.equal(mod(B*inv(c,P),P),mod(Bp*inv(qp*w,P),P));div++;}
 }
}
function mob(a){let s=1;for(let p=2;p*p<=a;p++)if(a%p===0){a/=p;s=-s;if(a%p===0)return 0;}return a>1?-s:s;}
function chi(t,f){t=mod(t,f);if(!t)return 0;for(let a=1;a<f;a++)if(mod(a*a,f)===t)return 1;return -1;}
function G(w,f,n,units){
 let re=0,im=0;
 for(let x=0;x<w;x++)if(!units||gcd(x,w)===1){
  const u=2*Math.PI*mod(n*x,w)/w,b=chi(x,f);
  re+=b*Math.cos(u);im+=b*Math.sin(u);
 }return [re,im];
}
for(const f of [3,5,7,11])for(let m=1;m<=26;m++)for(let n=-36;n<=36;n++){
 const w=f*m,[r,i]=G(w,f,n,true),[tr,ti]=G(f,f,1,false);
 let a=0;
 for(let d=1;d<=m;d++)if(m%d===0&&gcd(d,f)===1&&mob(d)){
  const t=m/d;if(n%t===0)a+=mob(d)*chi(d,f)*t*chi(n/t,f);
 }
 assert(Math.abs(r-tr*a)<1e-8);assert(Math.abs(i-ti*a)<1e-8);gauss++;
}
let a=-Infinity,b=-Infinity,c=-Infinity;
for(const z of [289950,290050])for(const s of [299890,300185])for(const q of [562400,562500]){
 a=Math.max(a,s+3*q-2000000);
 b=Math.max(b,2*(5400+2750)+2*s+q-z-1000000);
 c=Math.max(c,5400+5500+s-2*z);corners++;
}
assert.equal(a,-12315);assert.equal(b,-110780);assert.equal(c,-268815);
console.log({ctest,div,gauss,corners,strictHalfMicro:a,smallFloor:b,largeSecond:c});
