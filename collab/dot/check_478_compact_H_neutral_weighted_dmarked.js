const mod=(a,m)=>((a%m)+m)%m,gcd=(a,b)=>{a=Math.abs(a);while(b)[a,b]=[b,a%b];return a;};
const assert=(b)=>{if(!b)throw Error('mismatch');};
const inv=(a,m)=>{let b=m,x=1,y=0;a=mod(a,m);while(b){let q=Math.floor(a/b);[a,b]=[b,a-q*b];[x,y]=[y,x-q*y];}assert(a===1);return mod(x,m);};
const e=(a,m)=>{let u=2*Math.PI*mod(a,m)/m;return [Math.cos(u),Math.sin(u)];};
const plus=(x,y)=>[x[0]+y[0],x[1]+y[1]], mul=(x,y)=>[x[0]*y[0]-x[1]*y[1],x[0]*y[1]+x[1]*y[0]],scale=(x,s)=>[x[0]*s,x[1]*s];
const eq=(x,y)=>Math.hypot(x[0]-y[0],x[1]-y[1])<2e-9;
let single=0,double=0,shared=0,sharedBoth=0,kNonUnit=0,forcedZero=0,carrier=0;
for(const [r,p,R,P] of [[3,5,7,11],[5,3,11,7],[7,11,3,5]])for(const C of [2,4,6,8,9,12,13,14,21,17,19,25,33,49])for(const k of [-4,-2,-1,1,2,4]){
 if(gcd(C,p*P)>1||gcd(k,r*p*R*P)>1)continue;
 const M=C*r*R,ki=inv(k,r*R);
 for(const s of [-1,1])for(const A of [2,4,13,17,19,C]) {
  if(gcd(A,r*p*R*P)>1)continue;
  for(const d of [-15,-7,0,1,3,5,11,17,25])for(const h of [-2,1])for(const h1 of [-1,2]){
   if(Math.abs(h)>=Math.min(r,p)||Math.abs(h1)>=Math.min(R,P))continue;
   const f=(d,q,p0,hh)=>{const w=d-s*C*ki;return gcd(w,q*C)===1?e(s*hh*A*inv(p0*w,q*C),q*C):[0,0];};
   const g=d=>mul(f(d,r,p,h),f(d,R,P,-h1));
   const c=(q,p0,hh)=>gcd(d,C)===1&&C%q!==0?scale(e(s*hh*A*inv(q*p0*d,C),C),-1/q):[0,0];
   let a=[0,0],b=[0,0],ab=[0,0];
   for(let x=0;x<r;x++)a=plus(a,scale(g(d+x*(M/r)),1/r));
   for(let y=0;y<R;y++)b=plus(b,scale(g(d+y*(M/R)),1/R));
   for(let x=0;x<r*R;x++)ab=plus(ab,scale(g(d+x*C),1/(r*R)));
   assert(eq(a,mul(c(r,p,h),f(d,R,P,-h1))));
   assert(eq(b,mul(f(d,r,p,h),c(R,P,-h1))));
   assert(eq(ab,mul(c(r,p,h),c(R,P,-h1))));
   single+=2;double++;if(C%r===0||C%R===0)shared++;if(C%r===0&&C%R===0)sharedBoth++;
   if(gcd(k,C)>1)kNonUnit++;if(A%C===0)forcedZero++;
   if(gcd(d,C)===1&&gcd(r*p,C)===1){
    const Q=r*p,U=mod(A*inv(d,C),C),j=mod(-U*inv(C,Q),Q);
    assert((U+C*j)%Q===0);assert(mod(Q*s*h*A*inv(Q*d,C)-C*s*h*j-s*h*U,C*Q)===0);carrier++;
   }
  }
 }
}
(typeof text==="function"?text:console.log)({single,double,shared,sharedBoth,kNonUnit,forcedZero,carrier});
let zeroRows=0,neutralTuples=0;
function isPrime(v){if(v<2)return false;for(let k=2;k*k<=v;k++)if(v%k===0)return false;return true}
for(const S of [7,11,19,31])for(const t1 of Array.from({length:S+1},(_,i)=>S+i).filter(isPrime))
for(const C of [4,11,16,21,25,31,37])for(const A of [2,5,C,2*C,C+1])for(const k of [-2,1,3])for(const eps of [-1,1])
for(const d of [-9,-3,1,4,11,21]){
 if(gcd(A*k,t1)>1||gcd(d,C)>1||gcd(d-eps*C*inv(k,t1),t1)>1)continue;
 const U0=mod(A*inv(d,C),C), K=k*d-eps*C, V0=k*(d*U0-A)/C-eps*U0;
 const PP=Array.from({length:S+1},(_,i)=>S+i).filter(t2=>isPrime(t2)&&t2!==t1&&gcd(t2,A*C*k)===1);
 for(const span of [0,S,2*S])for(const act1 of [0,1])for(const act2 of [0,1]){
  let mass=0,possible=0,zero=0;
  for(let j=-span;j<=span;j++){
   const U=U0+C*j,V=V0+K*j;
   if(act1&&mod(V,t1))continue;
   possible++;
   let divisor=0;
   for(const p2 of PP)if(!act2||U%p2===0){
    if(act2&&U===0)zero++;
    mass+=(act1?1:1/t1)*(act2?1:1/p2);
    divisor++;
   }
   if(act1&&U===0)throw Error('missing true t1 zero exclusion');
   if(act2&&U!==0&&divisor>0)assert(S**divisor<=Math.abs(U)+1e-9);
  }
  assert(possible<= (act1?1+2*span/t1:1+2*span)+1e-9);
  if(zero)assert(!act1&&act2&&zero<=PP.length&&zero/t1<=2);
  const logmax=Math.log(Math.max(S,C*(span+1)))/Math.log(S);
  assert(mass<=(1+2*span/t1)*Math.max(2,logmax)+2+1e-9);
  neutralTuples++;zeroRows+=zero;
 }
}
(typeof text==="function"?text:console.log)({neutralTuples,zeroRows});

// A genuinely nonsmooth neutral d-weight may not be moved through P_r.
// Check both placements on actual finite neutral measures and report witnesses.
let weightedRows=0, noncommuting=0, activeZero=0;
for(const C of [2,4,9,13,23])for(const k of [-2,-1,1,2])for(const A of [4,29])for(const eps of [-1,1]){
 const r=3,p=5,R=7,P=11,t1=13,M=C*r*R;
 const k1=inv(k,t1),kr=inv(k,r*R);
 for(const t2 of [17,19,31]){
  if(gcd(A*k*C,t2)!==1) continue;
  const nu=d=>{
   const w=d-eps*C*k1;if(gcd(w,t1*C)!==1)return 0;
   const U0=mod(A*inv(d,C),C),K=k*d-eps*C,V0=k*(d*U0-A)/C-eps*U0;
   let total=0;
   for(let z=-2*t1;z<=2*t1;z++){
    const U=U0+C*z,V=V0+K*z;
    for(const i of [0,1])for(const j of [0,1]){
     if(i&&mod(V,t1)||j&&mod(U,t2))continue;
     if(i&&U===0)throw Error('active zero among weighted rows');
     if(!i&&j&&U===0)activeZero++;
     total+=(i?1:1/t1)*(j?1:1/t2);
    }
   }
   return total;
  };
  const wave=(d,q,p0,sgn)=>{
   const w=d-eps*C*kr;
   if(gcd(w,q*C)!==1)return [0,0];
   let out=[0,0];
   for(const h of [-1,1,2]){
    const coef=1+(mod(t2*(q+h)+h*q,13))/17;
    out=plus(out,scale(e(eps*A*h*sgn*inv(p0*w,q*C),q*C),coef));
   }
   return out;
  };
  const f=d=>mul(wave(d,r,p,1),wave(d,R,P,-1));
  const proj=(s,d,phi)=>{
   let z=[0,0];for(let v=0;v<s;v++)z=plus(z,phi(d+v*M/s));return scale(z,1/s);
  };
  for(const d of [-2*M-1,-65,-36,-11,-2,0,1,2,6,19,40,M+1]){
   const ar=proj(r,d,f),br=proj(R,d,f),ab=proj(R,d,x=>proj(r,x,f));
   const marked=plus(plus(ar,br),scale(ab,-1));
   const primitive=plus(f(d),scale(marked,-1)),weight=nu(d);
   assert(eq(scale(f(d),weight),plus(scale(marked,weight),scale(primitive,weight))));
   const wrong=proj(r,d,x=>scale(f(x),nu(x)));
   if(!eq(wrong,scale(ar,weight)))noncommuting++;
   weightedRows++;
  }
 }
}
assert(weightedRows===2880&&noncommuting>0);
(typeof text==="function"?text:console.log)({weightedRows,noncommuting,activeZero});
