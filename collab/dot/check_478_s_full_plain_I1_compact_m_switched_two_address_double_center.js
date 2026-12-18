"use strict";

const mod = (a,m) => ((a % Math.abs(m)) + Math.abs(m)) % Math.abs(m);
const div = (a,b) => b !== 0 && (a % b === 0);
function gcd(a,b) {
  a = Math.abs(a); b = Math.abs(b);
  while (b) [a,b] = [b,a%b];
  return a;
}
function inv(a,m) {
  m = Math.abs(m);
  if (m === 1) return 0;
  let r0=m, r1=mod(a,m), b0=0, b1=1;
  while(r1) {
    const q=Math.floor(r0/r1);
    [r0,r1]=[r1,r0-q*r1]; [b0,b1]=[b1,b0-q*b1];
  }
  if (r0!==1) throw Error("nonunit inverse");
  return mod(b0,m);
}
function ck(b,m) { if(!b) throw Error(m); }

let seed=11357991;
function rn(n) {seed=(Math.imul(seed,1664525)+1013904223)>>>0; return (seed>>>8)%n;}
const primes=[5,7,11,13,17,19,23,29,31];
const jList=[1,2,4,8,9,16,21,25,35,43,49,77,85,99,121,143,169,221];
const As=[101,121,137,221,293,317,301,333,391,521,913,990,1231,1729,1785,2401];
function tuple() {
  const ps=primes.slice();
  return Array.from({length:4},()=>ps.splice(rn(ps.length),1)[0]);
}
let raw=0, randomCandidates=0, nonpass=0, means=0, signedPhases=0;
let restoredP=0, restoredPmu=0, restoredRmu=0, restoredRC=0, restoredPC=0;
let trueZeros=0, allSigns=new Set(), sharedJk=0, zeroCut=0, pOrder=0;
function checkMean(r,p,ur,up,eps) {
  const Q=r*p, u0=mod(ur+r*mod((up-ur)*inv(r,p),p),Q);
  // Exponential test of all three zero means, and the weighted product,
  // separately at both actual h signs; exact support is 0<|h|<min(r,p).
  for(const h of [-Math.min(r,p)+1,-1,1,Math.min(r,p)-1]) {
    const total=[[0,0],[0,0],[0,0],[0,0]];
    for(let u=0;u<Q;u++) {
      const t=-2*Math.PI*eps*h*u/Q, a=Math.cos(t), b=Math.sin(t);
      const ir=+(mod(u,r)===ur), ip=+(mod(u,p)===up);
      const g=[1,ir,ip,(ir-1/r)*(ip-1/p)];
      for(let s=0;s<g.length;s++){total[s][0]+=g[s]*a;total[s][1]+=g[s]*b;}
    }
    for(let i=0;i<3;i++) ck(Math.hypot(...total[i])<1e-8,"single/full centered mean");
    const z=-2*Math.PI*eps*h*u0/Q;
    ck(Math.hypot(total[3][0]-Math.cos(z),total[3][1]-Math.sin(z))<1e-8,
       "double centered product with either h sign");
    means++;
  }
}
for(let it=0;it<95000;it++) {
  const [r,p,t1,t2]=tuple(), j=jList[rn(jList.length)], A=As[rn(As.length)];
  const Q=r*p, T=t1*t2, c=j*p*t2;
  if(gcd(j,Q*T)!==1 || gcd(A,Q*T)!==1) continue;
  const k=(rn(2)?1:-1)*(1+rn(4)), eps=rn(2)?1:-1;
  if(gcd(k,A)!==1) continue;
  let lam,mu;
  if(it%4===0) {
    // Independently chosen trial raw Fourier integers, mostly nonpassing.
    lam=(rn(7)-3)*c+rn(c);
    mu=(rn(7)-3)*j*t2+rn(j*t2);
    randomCandidates++;
  } else {
    const z=rn(c);
    if(gcd(z,c)!==1) continue;
    const b=mod(A*inv(r*t1*z,c),c);
    // The original phase only pairs k with p,t2. Use its inverse there,
    // multiplying by j before taking the representative modulo c.
    lam=z-eps*j*inv(k,p*t2)+(rn(7)-3)*c;
    mu=r*b+(rn(15)-7)*j*t2;
  }
  if(!lam || !mu || gcd(lam,r*p*t2)!==1) continue;
  const zKl=mod(lam+eps*j*inv(k,p*t2),c);
  let passRaw=false,l=0;
  if(gcd(zKl,c)===1) {
    const b=mod(A*inv(r*t1*zKl,c),c);
    passRaw=div(mu-r*b,j*t2);
    if(passRaw) l=(mu-r*b)/(j*t2);
  }
  const n=t1*mu,D=n*lam-A,L=lam*k+eps*j;
  ck(D!==0,"D cannot vanish");
  let C=0,e=0;
  if(div(D,j)) {e=D/j; C=e*k+eps*n;}
  const passNew=gcd(lam,j)===1 && div(D,j) && div(C,t2) && !div(L,p);
  ck(passRaw===passNew,"completed original period vs new exterior gates");
  if(!passRaw) { nonpass++; continue; }
  ck(!div(L,t2) && gcd(mu,t2)===1 && !div(D,t2),"true t2 units");
  if(div(D,p)) restoredP++;
  if(div(mu,p)) restoredPmu++;
  if(div(mu,r)) restoredRmu++;
  if(div(C,r)) restoredRC++;
  if(div(C,p)) restoredPC++;
  if(gcd(j,k)>1) sharedJk++;
  if(Math.abs(k)>=j) pOrder++;
  allSigns.add(JSON.stringify([Math.sign(k),eps,Math.sign(lam),Math.sign(mu)]));
  const n0=mod(A*inv(lam,j),j),e0=(lam*n0-A)/j;
  const y=(n0-n)/j, C0=e0*k+eps*n0;
  ck(Number.isInteger(y) && n===n0-j*y && e===e0-lam*y && C===C0-L*y,
     "exact relabeling n, e and C");
  const V=z=>j*z-n0, W=z=>L*z-C0;
  ck(t1*mu===-V(y)&& C===-W(y) && div(V(y),t1)&&div(W(y),t2),
     "actual y-side prime hits and sign");
  ck(lam*C0-e0*L===eps*A && gcd(lam,L)===1,"exact Möbius local determinant");
  const u0=mod(T*l,Q),ur=mod(n*inv(j,r),r),up=mod(C*inv(L,p),p);
  ck(mod(u0,r)===ur && mod(u0,p)===up,"raw h Poisson actual unique u congruence");
  for(const u of [u0-Q,u0,u0+Q,0,1,rn(500)-250]) {
    const x=u+y, U=j*u-n,F=u*L-C;
    ck(V(x)===U && W(x)===F && j*W(x)===L*V(x)+A*k,"exact signed left address");
    ck((div(V(x),r)&&div(W(x),p))===(mod(u,Q)===u0),"u h condition both ways");
    if(u===0 && mod(u,Q)===u0) trueZeros++;
    if(!F) {ck(div(A*j,L),"fixed-k selector covers a passive F=0");zeroCut++;}
  }
  if((raw%13)===0) checkMean(r,p,ur,up,eps);
  for(const pp of [p,t2]) {
    const li=inv(L,lam*pp);
    for(const b of [-3,0,5]) {
      // Test signed negative lam as well: e_m uses a signed denominator.
      ck(div(b*C0*inv(L,pp)*lam-b*e0-eps*b*A*li,lam*pp),
         "finite reciprocity in signed lam,p chart");
      ck(mod(C0*inv(L,pp),pp)===mod(e0*inv(lam,pp)+eps*A*inv(lam,pp)*inv(L,pp),pp),
         "k-independent local additive shift");
      signedPhases++;
    }
  }
  raw++;
}
{
  // Actual exterior passing p-root with F=0 only on a passive r row.
  const A=209,j=17,k=2,lam=1,n=1127,p=5,r=23,t1=7,t2=13;
  const L=lam*k+j,C=(n*lam-A)*k/j+n,u=C/L;
  ck(div(n,t1)&&div(C,t2)&& !div(L,p)&& Number.isInteger(u)
    && div(j*u-n,r)===false && div(A*j,L),"genuine removed fixed-k selector");
  zeroCut++;
}
ck(raw>2000 && nonpass>1000 && randomCandidates>1000,"passing and failing raw cases");
ck(restoredP>10 && restoredPmu>10 && restoredRmu>10 && restoredRC>10 && restoredPC>10,
  "all restored prime usages actually tested");
ck(sharedJk>10 && allSigns.size===16 && means>400 && trueZeros>0,"multiple signs and real axes");
console.log(JSON.stringify({raw,nonpass,randomCandidates,means,signedPhases,restoredP,
 restoredPmu,restoredRmu,restoredRC,restoredPC,sharedJk,trueZeros,zeroCut,pOrder,
 signedTypes:allSigns.size}));
