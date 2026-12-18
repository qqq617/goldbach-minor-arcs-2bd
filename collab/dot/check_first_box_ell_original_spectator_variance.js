"use strict";
const assert=require("node:assert/strict");
const mod=(a,q)=>((a%q)+q)%q;
const gcd=(a,b)=>b?gcd(b,a%b):Math.abs(a);
const inv=(a,m)=>{for(let j=0;j<m;j++)if(mod(j*a,m)===mod(1,m))return j;throw Error("nonunit");};
let crt=0,cross=0,corners=0;
for(const P of [35,55,65])for(const R of [77,143,187].filter(R=>gcd(P,R)===1))for(let q=1;q<=12;q++)if(gcd(q,P*R)===1)
 for(let h=-214;h<=214;h++)if(h){
  const eta=mod(h*inv(R,P),P), k=(h-R*eta)/P, ell=q*h;
  assert.equal(k,Math.floor(k));
  assert.equal(mod(ell*inv(R,P),P),mod(q*eta,P));
  assert.equal(mod(ell*inv(P,R),R),mod(q*k,R));crt++;
 }
function K(w,n,a){
 let re=0,im=0;
 for(let z=1;z<w;z++)if(gcd(z,w)===1){
  const t=2*Math.PI*mod(n*z+a*inv(z,w),w)/w;
  re+=Math.cos(t);im+=Math.sin(t);
 }return [re,im];
}
for(const w of [2,3,4,5,8,9,11])for(const [P,R,T] of [[13,17,19],[19,13,23]])if(gcd(P*R*T,w)===1)for(let eta=0;eta<P;eta++)for(let n=1;n<=3;n++)for(let n1=1;n1<=3;n1++)for(const [s,s1] of [[0,0],[1,-1]]){
 const kr=-Math.floor(R*eta/P),kt=-Math.floor(T*eta/P);
 const a=R*eta+P*kr,a1=T*eta+P*kt;
 let re=0,im=0;
 for(let j=0;j<w;j++){
  const [x,y]=K(w,n,eta*inv(P,w)+(kr+j+s)*inv(R,w));
  const [u,v]=K(w,n1,eta*inv(P,w)+(kt+j+s1)*inv(T,w));
  re+=x*u+y*v;im+=y*u-x*v;
 }
 const [xr,xi]=K(w,n*T-n1*R,(a-a1+P*(s-s1))*inv(P*R*T,w));
 assert(Math.abs(re/w-xr)<1e-9);assert(Math.abs(im/w-xi)<1e-9);cross++;
}
let M=-Infinity;
for(const z of [289950,290050])for(const s of [299890,300185])for(const q of [562400,562500]){M=Math.max(M,2*s+3*q-z-2000000);corners++;}
assert.equal(M,-2080);assert.equal(M-9000,-11080);
console.log({crt,cross,corners,worstHalfMicro:M,atB003:M-9000});
