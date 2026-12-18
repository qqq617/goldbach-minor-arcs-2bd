"use strict";
const assert=(t,s)=>{if(!t)throw Error(s);};
const mod=(a,n)=>((a%n)+n)%n;
const J=[0,-1,1,0];
const mul=([a,b,c,d],[e,f,g,h])=>[a*e+b*g,a*f+b*h,c*e+d*g,c*f+d*h];
const det=([a,b,c,d])=>a*d-b*c;
const mv=([a,b,c,d],[e,f])=>[a*e+b*f,c*e+d*f];
const cp=([a,b],[c,d])=>a*d-b*c;
const q=[3,5,7,11],N=q.reduce((a,b)=>a*b,1);
let counts={coordinates:0,flags:0,full:0,artificialNonunits:0,anova:0,overlap:0,passOverlap:0,offdiagOverlap:0,corners:0};
for(const d of [1,2,13,17])for(let X=-17;X<=17;X++)for(let L0=1;L0<=11;L0+=2)
for(let E=-21;E<=21;E+=2)for(let n0=-5;n0<=7;n0+=3){
  const x=d*X,L=d*L0,A=x*n0-L*E;
  if(A<=0||q.some(p=>A%p===0))continue;
  const B=mul(mul(J,[x,L,E,n0]),J),Bd=mul(mul(J,[X,L0,E,n0]),J);
  assert(det(B)===A&&det(Bd)*d===A,"determinant");
  assert(B.every((a,i)=>a===Bd[i]*(i<2?1:d)),"primitive row split");
  const M=13,W=17;
  // Square c' using exact factors from the two a() points.
  assert(BigInt(Bd[2]**2*(d*N)*N*d)*BigInt(A*M*W)===BigInt((L*N)**2)*BigInt(M*W*A),"real scales");
  assert(Bd[0]*M*L===-n0*N*Bd[2]*d*M/N,"left coordinate");
  counts.coordinates++;
  for(const ep of [-1,1])for(const k of [-13,-2,1,2,13])for(const u of [-13,-2,0,3,13]){
     const y=x-ep*k*L,F=E-ep*k*n0;
     const pass=[(E-x*u)%q[0]===0,(F-y*u)%q[1]===0,E%q[2]===0,F%q[3]===0];
     const v=[[0,1],[ep*k,1],[0,1],[ep*k,1]],out=[[-d*u,1],[-d*u,1],[0,1],[0,1]];
     for(let p=0;p<4;p++){
       assert(pass[p]===(cp(mv(Bd,v[p]),out[p])%q[p]===0),"true projective flag table");
       const intended=p===0||p===2?x:y;
       if(pass[p])assert(intended%q[p]!==0,"unit follows at own active gate");
       if(!pass[p]&&intended%q[p]===0&&pass.every((a,i)=>i===p||a))counts.artificialNonunits++;
       counts.flags++;
     }
     if(pass.every(a=>a))counts.full++;
     const rebased=mul(Bd,[1,ep*k,0,1]);
     assert(rebased[3]*W*L===-(x-ep*k*L)*W*rebased[2],"right coordinate and k shift");
  }
}
for(let mask=0;mask<16;mask++){
  const K=q.map((p,i)=>(mask&(1<<i))?(p+1):0);
  const full=K.reduce((a,b)=>a*b,1);
  let sum=0;
  for(let J=0;J<16;J++){
    let prod=1;for(let i=0;i<4;i++)if(J&(1<<i))prod*=K[i]-1;
    sum+=prod;counts.anova++;
  }
  assert(sum===full,"projective Haar means with exact denominator");
}
const primes=[101,103,107,109];
for(const d of [1,2,3,4])for(let missing=0;missing<4;missing++){
  const active=[0,1,2,3].filter(i=>i!==missing),moving=active.filter(i=>i<2),fixed=active.filter(i=>i>=2);
  assert(d*(450+440)<primes[0]*primes[1]&&d*450<primes[2]*primes[3],"wide no-wrap gates");
  for(let u=-220;u<=220;u+=2)for(let v=-220;v<=220;v++){
    const q0=primes[active[0]],target=active[0]<2?d*(v-u):0;
    const b0=-450*d+mod(target+450*d,q0);
    for(let b=b0;b<=450*d;b+=q0){
      counts.overlap++;
      if(!active.every(i=>mod(b-(i<2?d*(v-u):0),primes[i])===0))continue;
      if(moving.length===2){
        assert(b===d*(v-u)&&(v-u)%primes[fixed[0]]===0,"two moving overlap");
      }else{
        assert(b===0&&(v-u)%primes[moving[0]]===0,"one moving overlap");
      }
      counts.passOverlap++;if(v!==u)counts.offdiagOverlap++;
    }
  }
}
const mx=[-Infinity,-Infinity,-Infinity,-Infinity];
for(const ss of [1476450,1476550])for(const g of [272000,282500]){
 const loss=[(ss+g+45000)/2,40250/2,0,0];
 for(let i=0;i<4;i++){
   mx[i]=Math.max(mx[i],-5000000+1093750+(i-(i===3?.5:0))*ss+154000+loss[i]);
   counts.corners++;
 }
}
assert(mx[3]===-60875&&mx.every(v=>v<0),"strict normalized degrees");
assert(-40000+11500+7000+1000+6750+10000===-3750,"artificial unit extension");
assert(counts.full>0&&counts.artificialNonunits>0&&counts.offdiagOverlap>0,"nonvacuous artificial and overlap checks");
console.log(JSON.stringify({counts,mx,largeGcd:-3750,units:1e-7},null,2));