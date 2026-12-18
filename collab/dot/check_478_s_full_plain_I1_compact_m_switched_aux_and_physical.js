// Exact arithmetic profile for the true auxiliary switched leaf.
const assert=(ok,s)=>{if(!ok)throw Error(s)};
const abs=x=>x<0n?-x:x;
const md=(a,m)=>((a%m)+m)%m;
const gc=(a,b)=>b===0n?abs(a):gc(b,a%b);
function iv(a,m){
 let x=md(a,m),y=m,s=1n,t=0n;
 while(y!==0n){const q=x/y;[x,y]=[y,x-q*y];[s,t]=[t,s-q*t];}
 assert(x===1n,"nonunit");return md(s,m);
}
const primes=[[13,17,19,23],[17,19,23,29],[19,23,13,17]].map(x=>x.map(BigInt));
const coats=[[1,1,1,1],[2,3,9,5],[4,5,25,7],[3,4,2,7],[3,7,14,83],[5,2,32,37],[7,11,11,31],[4,243,81,3]].map(x=>x.map(BigInt));
let cases=0,p2=0,t22=0,both=0,shared=0,jsA=0,right0=0,neg=0;
for(const [r,p,t1,t2] of primes)for(const [a,d,d0,App] of coats){
 const Q=r*p,T=t1*t2,P=p*t2,R=r*t1,A=d*d0*App;
 assert(gc(A*a,Q*T)===1n&&gc(a,A)===1n,"invalid test leaf");
 for(const j of [1n,2n,5n,7n,37n,p,p*p,t2,t2*t2,p*p*t2*t2]) {
  if(gc(j,a*R)>1n)continue;
  const c=j*P;
  for(const eps of [1n,-1n])for(const k of [a,-a,2n*a,-2n*a]){
   if(abs(k)>=p || abs(k)>=r || abs(k)>=t1 || abs(k)>=t2 || gc(k,A)>1n)continue;
   const x0=md(eps*iv(k,P),P);
   for(const x of [1n,2n,3n,7n,11n,x0,md(x0+j,p*t2),md(c-1n,c)]){
    if(gc(x,c)>1n)continue;
    const b=md(App*iv(a*R*x,c),c);
    for(const lv of [-1n,0n,1n,2n])for(const l of [-17n,-1n,0n,1n,22n]){
     const la=x-eps*j*iv(k,P)+lv*c;
     const mu=r*b+j*t2*l;
     const u0=md(a*d*T*l*iv(d0,Q),Q);
     const u=u0>Q/2n?u0-Q:u0;
     
     const h=l<0n?-1n:1n;
     const m=eps*a*d*T*h*iv(d0,Q)+5000n*Q;
     assert((d0*m-eps*a*d*T*h)%Q===0n,"wrong m/h sign");
     assert((la-x+eps*j*iv(k,P))%c===0n,"wrong right sign");
     const shift=m-eps*a*d*T*h*iv(d0,Q);
     assert((l*shift)%Q===0n && (mu-r*b)*m-(r*c/Q)*l*eps*a*d*T*h*iv(d0,Q)===(r*c/Q)*l*shift,"wrong m phase");
     assert((d0*u-a*d*T*l)%Q===0n,"wrong h phase");
     assert(md(a*t1*mu*x-App,j*t2)===0n,"true jt2 gate");
     const D=a*t1*mu*la-App;
     assert(D!==0n && D%j===0n,"zero determinant or lost divisor");
     const e=D/j,L=la*k+eps*j,C=e*k+eps*a*t1*mu,U=d0*j*u-a*d*t1*mu,F=d0*u*L-d*C;
     assert(C%t2===0n&&U%r===0n,"t2 or r missing");
     assert(U*L+d*App*k===j*F&&(U*L+d*App*k)%p===0n,"p product mismatch");
     assert(C!==0n&&U!==0n&&F!==0n&&mu!==0n,"forbidden zero");
     if(la===0n){assert(j===1n,"lambda zero at j different from 1");++right0;}
     if(j%p!==0n)assert(F%p===0n,"ordinary p readback");
     if(j%(p*p)===0n)++p2;
     if(j%(t2*t2)===0n)++t22;
     if(j%(p*p*t2*t2)===0n)++both;
     if(gc(d,d0)>1n)++shared;
     if(gc(j,A)>1n)++jsA;
     if(eps<0n)++neg;
     ++cases;
    }
   }
  }
 }
}
assert(p2&&t22&&both&&shared&&jsA&&right0&&neg,"missing profile");
const den=1000000, lows=[];
let budgets=0;
for(const s of [147645,147655])for(const g of [27200,28250])
for(const a of [0,200])for(const d of [0,1000])for(const d0 of [0,140000,800000])
for(const K of [2*s,3*s])for(const vk of [0,9500])for(const mm of [0,500,3700])
for(const kk of [g,g-500]){
 const V=g+2*s-vk,Mnat=a+d-d0+6*s-K;
 if(Mnat<mm)continue; // empty positive-integer dyad if exponent negative
 const M=Mnat-mm;
 const U2=den-g-s,J2=den-d-d0+M+V-a-6*s;
 const amp2=2*(K+s+M+V-a-d-2*g-7*s)-U2-J2; // use h=s; cancels
 const ct2=2*(kk+den-d-d0-2*a-2*s-s);
 const compact2=2*(kk-g)-4*a-2*d-2*d0+(K-3*s)+(V-g-2*s)+(M-Mnat);
 assert(amp2+ct2===compact2,"true auxiliary exponent factorization");
 const axis2=2*(K+V-2*a-d-g-5*s)-U2;
 assert(axis2<=-U2-4*a-2*d,"zero-axis physical floor");
 lows.push([compact2,axis2,6*s-den]);
 ++budgets;
}
const caps=[0,1,2].map(j=>Math.max(...lows.map(x=>x[j])));
assert(caps[0]===0 && caps[1]===-824095 && caps[2]===-114070,"wrong caps");
console.log({cases,p2,t22,both,shared,jsA,right0,neg,budgets,caps,denominator:2*den});
