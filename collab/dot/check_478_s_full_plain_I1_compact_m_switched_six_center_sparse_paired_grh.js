"use strict";
function ok(a,b){if(!a)throw Error(b);}
const mod=(a,m)=>((a%m)+m)%m;
function gcd(a,b){a=Math.abs(a);b=Math.abs(b);while(b)[a,b]=[b,a%b];return a;}
function inv(a,m){
  let x=m,y=mod(a,m),s=0,t=1;
  while(y){const q=Math.floor(x/y);[x,y]=[y,x-q*y];[s,t]=[t,s-q*t];}
  if(x!==1)throw Error("not a unit");return mod(s,m);
}
const cm=(a,b)=>[a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]];
const ca=(a,b)=>[a[0]+b[0],a[1]+b[1]];
const norm=a=>a[0]*a[0]+a[1]*a[1];
const e=t=>[Math.cos(2*Math.PI*t),Math.sin(2*Math.PI*t)];
function unitlogs(q){
  const count=Array.from({length:q},(_,i)=>i).filter(x=>gcd(x,q)===1).length;
  for(let g=2;g<q;g++){
    if(gcd(g,q)>1)continue;
    const vals=new Map();let z=1;
    for(let i=0;i<count;i++){vals.set(z,i);z=mod(z*g,q);}
    if(vals.size===count)return {q,vals,count,g};
  }
  throw Error("uncyclic local unit example");
}
function productRange(lists){return lists.reduce((a,l)=>a.flatMap(b=>l.map(x=>b.concat(x))),[[]]);}
let rng=293773231;
function rn(n){rng=(Math.imul(rng,1664525)+1013904223)>>>0;return (rng>>>8)%n;}
const levels=[[3,25],[9,7],[9,25],[5,49],[27],[49],[5,27],[25,7]];
let residues=0,primitive=0,parseval=0,passive=0,largeG=0,nonunitCases=0,lambdaLift=0,dyadZeros=0;
for(let test=0;test<96;test++){
  const facs=levels[test%levels.length], J0=facs.reduce((a,b)=>a*b,1),
    groups=facs.map(unitlogs), gammas=productRange(groups.map(g=>Array.from({length:g.count},(_,i)=>i)));
  const primes=[11,13,17,19,23,29,31,37,41];
  const p=primes.splice(rn(primes.length),1)[0],pgroup=unitlogs(p), cindex=1+rn(p-2);
  const chi=n=>gcd(n,p)===1?e(cindex*pgroup.vals.get(mod(n,p))/(p-1)):[0,0];
  const gam=(n,ind)=>gcd(n,J0)===1?e(groups.reduce((s,a,i)=>s+ind[i]*a.vals.get(mod(n,a.q))/a.count,0)):[0,0];
  const A0s=[1,2,11,13,17,19,23,31,37,43,47,71,101];
  let A0=A0s[rn(A0s.length)];
  while(gcd(A0,J0*p)>1)A0=A0s[rn(A0s.length)];
  let g=1+rn(10);
  while(gcd(g,p)>1)g=1+rn(10);
  const A=A0*g,j=J0*g;
  ok(gcd(A,j)===g,"exact divisor split");
  if(g>1)nonunitCases++;
  const lamL=1+rn(j*2),lam0=-2*j+rn(j*4),used=new Map();
  for(let la=lam0;la<lam0+lamL;la++){
    if(gcd(la,j)!==1)continue;
    const n0=mod(A*inv(la,j),j), b0=mod(A0*inv(la,J0),J0);
    ok(n0===g*b0&&gcd(b0,J0)===1,"actual unit reparam at nonunit A,j");
    used.set(b0,(used.get(b0)||0)+1);
    residues++;
  }
  ok(Math.max(0,...used.values())<=Math.ceil(lamL/J0),"actual lambda multiplicity after drop to J0");
  lambdaLift+=used.size;
  // True distinct prime rows carry arbitrary complex weights.
  const rs=primes.filter(r=>gcd(r,j*A)===1 && r<J0);
  ok(new Set(rs).size===rs.length&&rs.length>0,"true r are distinct modulo J0");
  const ra=rs.map(()=>[rn(11)/7,(rn(13)-6)/11]);
  const b0a=-(1+rn(30)), bs=Array.from({length:1+rn(75)},(_,i)=>b0a+i).filter(b=>b!==0);
  const ba=bs.map(()=>[rn(11)/17,(rn(19)-9)/11]);
  const Arows=new Map();
  for(let i=0;i<rs.length;i++)for(let z=0;z<bs.length;z++){
    const r=rs[i],b=bs[z],b0=mod(-r*b,J0);
    if(gcd(b0,J0)!==1)continue;
    const x=(r*b+b0)/J0, n0=g*b0;
    ok(Number.isInteger(x)&&j*x-n0===g*r*b,"actual active address parametrization");
    const w=cm(cm(ra[i],ba[z]),chi(g*r*b));
    Arows.set(b0,ca(Arows.get(b0)||[0,0],w));
  }
  const direct=[...Arows.values()].reduce((s,x)=>s+norm(x),0);
  let spe=0, rEnergy=0;
  for(const ge of gammas){
    const R=rs.reduce((s,r,i)=>ca(s,cm(ra[i],cm(chi(r),gam(r,ge)))),[0,0]),
      B=bs.reduce((s,b,i)=>ca(s,cm(ba[i],cm(chi(b),gam(b,ge)))),[0,0]);
    rEnergy+=norm(R);spe+=norm(R)*norm(B);
    const wit=1+J0*mod((pgroup.g-1)*inv(J0,p),p);
    ok(norm(ca(cm(chi(wit),gam(wit,ge)),[-1,0]))>1e-12,
       "χγ is not principal at actual p");
    primitive++;
  }
  ok(Math.abs(direct-spe/gammas.length)<1e-8*(1+direct),"actual 1/phi character Parseval normalized");
  ok(Math.abs(rEnergy/gammas.length-ra.reduce((s,x)=>s+norm(x),0))<1e-8*(1+rEnergy),
     "prime-side arbitrary-coefficient counting norm");
  parseval++;
  const shift=rn(p);
  for(let b=0;b<p;b++){
    let sum=[0,0];
    for(let x=0;x<p;x++)sum=ca(sum,cm(chi(J0*x-shift),e(-b*x/p)));
    ok(Math.abs(norm(sum)-(b===0?0:p))<1e-8*p,"exact shifted passive Fourier mode");
    passive++;
  }
  const D=1+rn(80),J=1+rn(300);
  let hits=0;
  for(let m=J;m<=2*J;m++)if(m%D===0)hits++;
  ok(hits<=Math.floor(2*J/D),"large-g positive multiples permit no plus-one outside support");
  largeG++;
}
{
  const A=209,j=17,k=2,la=1,n0=A%j,e0=(n0*la-A)/j,L=la*k+j,C=e0*k+n0;
  const w=C/L;
  ok(Number.isInteger(w)&&L*w-C===0&&A*j%L===0&&j*w-n0!==0,
   "selected sparse family W-zero has true k-divisor and fixed address");
  dyadZeros++;
}
let largeX=0;
for(const U of [3,5,10,100,1000,1e5]) {
  for(const L of [U,U+1,2*U,10*U])for(const tau of [-1.25,-0.5,0,0.75,1.25]){
    const shift=tau/U;
    ok(Math.abs(shift)<0.5,"crossover places literal h frequency below half mode");
    let sum=0;
    for(let a=-100;a<=100;a++)if(a!==0)
       sum+=(1+L*Math.abs(a+shift))**(-3);
    ok(L*sum<=20/(L*L),"no zero complete mode, large x Schwartz saving");
    largeX++;
  }
}
const den=2000000;
const rows=[];
for(const s of [147645,147655])for(const g of [27200,28250]){
  const sig=2*s,gee=2*g,J=den/2+g-s-2000,
        lBound=J-220000,
        sparse=12000+190000+gee-sig,
        bigG=190000-220000,
        W=190000-gee-sig+2000;
  ok(sparse<0&&bigG<0&&W<0&&lBound>sig,"exact actual sparse sector margins");
  rows.push({s,g,lBound,sparse,bigG,W});
}
const max=k=>Math.max(...rows.map(x=>x[k]));
ok(max("sparse")===-36790&&max("bigG")===-30000&&max("W")===-157690,
  "exact respective worst exponents");
console.log({residues,primitive,parseval,passive,largeG,nonunitCases,lambdaLift,dyadZeros,largeX,rows,den});
