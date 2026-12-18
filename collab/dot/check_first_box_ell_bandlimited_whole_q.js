"use strict";
const assert=(a,b)=>{if(!a)throw Error(b)};
const mod=(x,n)=>((x%n)+n)%n;
const gcd=(a,b)=>{a=Math.abs(a);b=Math.abs(b);while(b)[a,b]=[b,a%b];return a};
const inv=(a,n)=>{let [r,s,v,t]=[n,mod(a,n),0,1];while(s){const q=Math.floor(r/s);[r,s]=[s,r-q*s];[v,t]=[t,v-q*t];} assert(r===1,"inverse unit");return mod(v,n);};
let crt=0, plateaux=0, overlaps=0, phases=0;
for(const p of [[23,29,31,37],[29,31,37,41],[31,37,41,43]]){
 const R=p[0]*p[1],P=p[2]*p[3],m=R*P;
 for(const d1 of [-1,1])for(const d2 of [-1,1])for(const d3 of [-1,1])for(const d4 of [-1,1]){
  const U=d1*m/p[0]+d2*m/p[1]+d3*m/p[2]+d4*m/p[3];
  assert(U===R*(p[3]*d3+p[2]*d4)+P*(p[1]*d1+p[0]*d2),"short two-role signed representatives");
  assert(4*Math.abs(U)<m&&gcd(U,m)===1,"true plateau and nonzero numerator");
  for(let k=-4;k<=4;k++) {
    assert((2*Math.abs(U+m*k)<m)===(k===0),"unique integer lift surviving compact Fourier support");
    plateaux++;
  }
  for(let q=1;q<=60;q++)if(gcd(q,m)===1)for(let w=2;w<=17;w++)if(gcd(w,m)===1){
   for(const k of [-2,-1,0,1,2])if((U+k*m)%q===0){
    const h=(U+k*m)/q;
    assert(mod(h*inv(w,m)-U*inv(q*w,m),m)===0,"right CRT sign");
    assert((2*Math.abs(q*h)<m)===(k===0),"physical integer h and cap");
    if(k===0&&gcd(q,w)>1)overlaps++;
    crt++;
   }
   for(const x of [-w-1,1,w+1])if(gcd(x,w)===1){
    const c=q*w;
    assert(mod(x,c)!==0,"nonzero #516 residue, including negative lift");
    for(let i=0;i<4;i++){
     const u=[d1,d2,d3,d4][i],r=p[i],M=r*c;
     assert(mod(r*u*x*inv(r,c)+c*u*x*inv(c,r)-u*x,M)===0,"exact reciprocity");
     phases++;
    }
   }
  }
 }
}
assert(overlaps>0,"genuine q,w overlap tested");
let ex1=-Infinity,ex2=-Infinity,minC=Infinity,maxSK=-Infinity;
for(const z of [289950,290050])for(const sigma of [299890,300185])for(const q of [562400,562500]){
 ex1=Math.max(ex1,z+q-1000000); ex2=Math.max(ex2,sigma+q-1000000);
 minC=Math.min(minC,z+sigma-5400-2750);maxSK=Math.max(maxSK,z+q+2*sigma-1000000);
}
assert([ex1,ex2,minC,maxSK].join(",")==="-147450,-137315,581690,452920","exact native scale corners");
console.log({crt,plateaux,overlaps,phases,ex1,ex2,minC,maxSK});