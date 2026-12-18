"use strict";
const assert=(a,b)=>{if(!a)throw Error(b)};
const mod=(x,n)=>((x%n)+n)%n;
const gcd=(a,b)=>{a=Math.abs(a);b=Math.abs(b);while(b)[a,b]=[b,a%b];return a};
const inv=(a,n)=>{let [r,s,v,t]=[n,mod(a,n),0,1];while(s){const q=Math.floor(r/s);[r,s]=[s,r-q*s];[v,t]=[t,v-q*t];}assert(r===1,"expected inverse");return mod(v,n);};
let phase=0,overlap=0,reps=0,zeros=0;
for(const [r,R0,p,P0] of [[11,13,17,19],[13,17,19,23]]) {
 const R=r*R0,M=p*P0,m=R*M;
 for(const w of [4,6,8,9,10]) for(let q=2;q<22;q++) if(gcd(q*w,m)===1){
 const c=q*w;
 for(let x=0;x<c;x++)if(gcd(x,w)===1)for(let k=-4;k<=4;k++){
  const theta=x+k*c;
  if(theta%R0!==0)continue;
  const Z=theta/R0,z=mod(x*inv(R,w),w),l=(r*z-Z)/w;
  assert(Number.isInteger(l),"literal left residue");
  for(let j=-8;j<=8;j++)if((theta-c*j)%r===0){
   assert(theta!==0&&theta-c*j!==0,"no false zero representative");
   const ell=mod(-j*inv(R0,r),r),a=(j+ell*R0)/r,b=(l-ell*q)/r;
   assert(Number.isInteger(a)&&Number.isInteger(b),"affine dual exact constraints");
   assert((theta-c*j)/r===(x+c*(k-j))/r,"same k line");
   for(const V of [P0+2*p,2*P0-p,-P0-3*p]){
    const h0=mod(R*V*inv(q,M),M),k0=(q*h0-R*V)/M;
    assert(Number.isInteger(k0),"integer translation before inverse");
    const L=q*z*h0*inv(M,w)-z*k0+w*b*k0;
    const U=theta*V*inv(M,c);
    assert(mod(L-U,c)===0,"complete phase retains true spectator address");
    phase++;
    if(gcd(q,w)>1)overlap++;
   }
   reps++;
  }
 }}
 for(let u=-5;u<=5;u++)if(u!==0)for(const P of [p,P0])for(let q=7;q<=2*P;q++)if(u*P%q===0){
  assert(q%P===0&&(u%(q/P))===0,"single digit zero only true restored prime multiple");
  zeros++;
 }
}
assert(overlap>0,"q/w non-coprime cases verified");
let vol=-Infinity,floor=-Infinity,h1=-Infinity,h2=-Infinity;
for(const z of [289950,290050])for(const s of [299890,300185])for(const q of [562400,562500]){
 const F=z+s-q;
 vol=Math.max(vol,3200-F/2);
 floor=Math.max(floor,3200+(q-2*z)/2);
 h1=Math.max(h1,3*5400+F-s/2);
 h2=Math.max(h2,4*5400+F-z+2750);
}
assert([vol,floor].join(",")==="-10470,-5500","linear narrow-J exponent");
assert(h1<-100000&&h2<-230000,"composite W one-atom nonzero h strict");
console.log({phase,overlap,reps,zeros,vol,floor,h1,h2});