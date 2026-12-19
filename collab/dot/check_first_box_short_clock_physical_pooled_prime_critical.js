"use strict";
const gcd=(a,b)=>b?gcd(b,a%b):Math.abs(a);
const mod=(x,p)=>((x%p)+p)%p;
const inv=(x,p)=>{for(let a=0;a<p;a++)if(mod(a*x,p)===1)return a;throw Error("not unit")};
let ids=0,centers=0,zeroT=0,neg=0,meani=0,meant=0;
for(const v of [-17,-13,11,19])for(const z of [-15,-9,-5,2,3,10,21])if(gcd(v,z)===1)
for(const A of [11,55,121,357])for(const sig of [-1,1])
for(const d of [-6,-3,1,3,8])for(const dd of [-6,-3,1,3,8]){
 const U=v-d*z,V=v-dd*z;if(!U||!V)continue;
 const b0=mod(sig*A*inv(z,Math.abs(v)),Math.abs(v));
 for(const p of [3,5,7,11,13]){
  if(gcd(p,U*V)!==1)continue;
  const n0=(U*b0+sig*A*d)/v,n1=(V*b0+sig*A*dd)/v;
  if(!Number.isInteger(n0)||!Number.isInteger(n1))throw Error("integrality");
  const alpha=mod(-n0*inv(U,p),p),beta=mod(-n1*inv(V,p),p);
  let total=0;
  for(let t=-p;t<0;t++){
   const C=U*V*t+sig*A*(dd-d);let sum=0;
   if(C===0&&d!==dd){
    if((sig*A*(dd-d))%U||(sig*A*(dd-d))%V|| (U-V)/(dd-d)!==z||U+d*z!==v)
     throw Error("zero recovery");zeroT++;
   }
   for(let i=0;i<p;i++){
    const n=n0+U*i,nn=n1+V*(i+t);
    if(U*nn-V*n!==C)throw Error("carrier");ids++;if(sig<0)neg++;
    const a=Number(mod(n,p)===0),b=Number(mod(nn,p)===0);
    const aa=Number(i===alpha),bb=Number(mod(i+t,p)===beta),c=Number(mod(C,p)===0);
    const left=(p*a-1)*(p*b-1),right=p*p*c*aa-p*(aa+bb)+1;
    if(left!==right)throw Error("center");centers++;sum+=right;
   }
   if(sum!==p*(p*Number(mod(C,p)===0)-1))throw Error("i mean");
   meani++;total+=sum;
  }
  if(total!==0)throw Error("t mean");meant++;
 }
}
const result={ids,centers,zeroT,neg,meani,meant};if(typeof text==="function")text(result);else console.log(result);