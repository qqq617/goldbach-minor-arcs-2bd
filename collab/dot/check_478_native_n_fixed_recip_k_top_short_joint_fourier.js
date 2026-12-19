// Native fixed-A ordinary short joint Fourier selector. Exact arithmetic only.
const assert=(v,m)=>{if(!v)throw Error(m);};
const mod=(x,m)=>(x%m+m)%m;
const gcd=(a,b)=>b?gcd(b,a%b):Math.abs(a);
function inv(a,p){if(p===1)return 0;for(let q=1;q<p;q++)if(mod(a*q,p)===1)return q;throw Error("nonunit");}
let crtRows=0,uChecks=0,ramRows=0,bothSigns=0,kGcd=0,centreRows=0,actualPositive=0,lowKWitness=0;
for(const [r,p,t1,t2] of [[5,7,11,13],[11,13,19,17],[7,11,13,5]]){
 const Q=r*p,T=t1*t2,R=r*t1,P=p*t2,N=Q*T;
 for(const a of [1,23])for(const delta of [1,29])
 for(const k of [-17,-3,-1,1,3,17])if(gcd(k,N)===1)
 for(const eps of [-1,1])for(let j=1;j<=16;j++)
 for(const x of [-7,-4,-1,1,4,7])if(gcd(x,j)===1){
  const Z=k*x+eps*j;
  if(!Z||gcd(x*j*Z,N)!==1)continue;
  const A=19*gcd(N,19)+1,Y0=mod(A*inv(x,j),j),D0=(x*Y0-A)/j,Yp0=eps*Y0+k*D0;
  assert(Z*Y0-j*Yp0===k*A&&(Yp0-eps*Y0)%k===0,"literal signed reference row");
  const d=gcd(j,Z),E=Math.abs(k);
  for(const m of [-2,-1,1,2])for(const n of [-2,-1,1,2]){
   const K=P*m+eps*R*n;
   assert(K!==0&&gcd(K,N)===1,"unit K includes all signs");
   if(Math.abs(K)<20)++lowKWitness;
   const lambda0=mod(-j*P*m-Z*R*n,N);
   assert(gcd(lambda0,N)===1&&lambda0===mod(-K*j-k*R*n*x,N),"common unit lambda and linear j lock");
   ++crtRows;
   if(k<0)++bothSigns;
   if(d>1)++kGcd;
   // An actual positive representative exists within a nonempty fixed interval in many records.
   if(lambda0>=N/12 && lambda0<=N/3)++actualPositive;
   for(const u of [-17,-1,1,9,19])if(gcd(u,Q)===1){
    const gammaR=t1*mod(delta*inv(a*t1,r)*j*u,r);
    const gammaP=t2*mod(delta*inv(a*t2,p)*Z*u,p);
    assert(gammaR%t1===0 && mod(a*gammaR-delta*j*u,r)===0,"effective first root");
    assert(gammaP%t2===0 && mod(a*gammaP-delta*Z*u,p)===0,"effective second root");
    const c=delta*inv(a*T,Q)*lambda0;
    assert(mod(-P*m*gammaR-R*n*gammaP-T*c*u,N)===0,"CRT u phase incl sign");
    ++uChecks;
   }
   for(const h of [-3,-1,1,2]){
    const c=delta*inv(a*T,Q)*lambda0-eps*h, B=delta*lambda0-eps*a*T*h;
    for(const q of [r,p]) assert((c%q===0)===(B%q===0),"Ramanujan scaling");
    assert(B!==0,"lambda T-unit");
    ++ramRows;
   }
   const C=(lambda0+j*P*m+Z*R*n)/N;
   assert(Number.isInteger(C),"linked integer center");
   const den=Math.abs(k*R*Z),sgn=Math.sign(k*R*Z), seen=new Set();
   for(let ell=0;ell<E;ell++){
    const rhs=C+x*ell;
    if(rhs%d!==0)continue;
    const s0=mod((rhs/d)*inv(j/d,Math.abs(Z/d)),Math.abs(Z/d));
    for(let q=0;q<d;q++){
      const s=s0+(Z/d)*q,t=(rhs-j*s)/Z;
      assert(Number.isInteger(t),"full delta ridge");
      const num=s*k*R+eps*ell*R-k*m;
      const point=mod(sgn*num,den);
      seen.add(point);
      const exact=-k*A*num*P-m*Y0*k*P*Z-n*Yp0*k*R*Z-lambda0*Yp0*k;
      assert(mod(exact,Math.abs(k*N*Z))===0,"signed reference phase and last real shift");
      ++centreRows;
    }
   }
   assert(seen.size===E,"k centres exactly, not a gain");
   const pts=[...seen];
   for(const pt of pts) assert(mod(k*(pt-pts[0]),den)===0,"centre phases agree at fixed integer A");
  }
 }
}
assert(kGcd&&bothSigns&&actualPositive&&lowKWitness,"genuine cases");
let endpointRows=0,firstEndpoints=0,lowPrimeRows=0;
for(const N of [257,511,1021,3071])for(const J of [25,64,120])
for(const V of [15,55,95])for(const K of [-51,-13,-1,1,13,51])
for(const j0 of [-200,-40,-1,0,33,111])for(const shift of [-97,-31,0,71]){
 let ct=0;
 for(let j=j0;j<j0+J;j++)if(mod(-K*j+shift,N)<V)++ct;
 assert(ct<=(Math.ceil(Math.abs(K)*J/N)+2)*(Math.ceil(V/Math.abs(K))+1),"integer segment endpoints");
 if(Math.abs(K)>=N/J&&Math.abs(K)<=V){
  assert(ct<=8*J*V/N,"actual large-K simplified endpoint");++firstEndpoints;
 }
 ++endpointRows;
}
for(const [r,t1,t2] of [[11,17,19],[13,11,17],[19,11,13]])
for(const m of [-4,-2,-1,1,2,4])for(const n of [-4,-2,-1,1,2,4])
for(const eps of [-1,1])for(const cap of [1,9,21,60,90]){
 let count=0; for(let p=2;p<=299;p++)if(Math.abs(p*t2*m+eps*r*t1*n)<cap)++count;
 assert(count<=1+2*cap/(t2*Math.abs(m)),"low K genuine fourth interval");++lowPrimeRows;
}
// Fixed exponent ledger; base physical inputs below are in millionths, outputs 1/4M.
let minJ=Infinity,corners=0;
for(const sigma of [145000,147655])for(const g of [27200,40000])
for(const eta of [0,1300])for(const yb of [-1000,1000])for(const yv of [-1000,1000])
for(const vd of [-275,275])for(const delta of [0,1000]){
  minJ=Math.min(minJ,2000000+2*g-14*sigma+2*eta+2*yb+2*yv-2*vd-4*delta);++corners;
}
assert(minJ===-21320,"J/S^3 actual lower exponent");
const raw=3000,shift=9200,range=520000,primeSaving=-580000;
const large=raw+shift+range+primeSaving+9100,small=raw+shift+range+primeSaving-minJ;
assert(large===-38700&&small===-26480,"both exact fixed margins");
console.log({crtRows,uChecks,ramRows,bothSigns,kGcd,centreRows,actualPositive,lowKWitness,endpointRows,firstEndpoints,lowPrimeRows,corners,minJ,large,small});