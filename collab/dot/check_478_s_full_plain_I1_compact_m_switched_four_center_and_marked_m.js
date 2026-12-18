"use strict";
const abs=x=>x<0n?-x:x;
const mod=(x,m)=>((x%abs(m))+abs(m))%abs(m);
const div=(x,m)=>m!==0n&&x%m===0n;
function gcd(a,b){a=abs(a);b=abs(b);while(b)[a,b]=[b,a%b];return a;}
function inv(a,m) {
  m=abs(m);
  if(m===1n)return 0n;
  let r0=m,r1=mod(a,m),b0=0n,b1=1n;
  while(r1){const q=r0/r1;[r0,r1]=[r1,r0-q*r1];[b0,b1]=[b1,b0-q*b1];}
  if(r0!==1n)throw Error("nonunit inverse");
  return mod(b0,m);
}
function crt(a,r,b,p){return mod(a+r*mod((b-a)*inv(r,p),p),r*p);}
function ck(ok,label){if(!ok)throw Error(label);}
let seed=87221319;
function rn(n){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return (seed>>>8)%n;}
const primes=[5n,7n,11n,13n,17n,19n,23n,29n,31n];
const base=[1n,1n,2n,3n,4n,8n,9n,12n,49n,221n,503n];
const As=[101n,121n,137n,209n,217n,221n,293n,317n,301n,333n,391n,521n,913n,990n,1231n,1729n,1785n,2401n];
const rnBig=n=>BigInt(rn(Number(n)));
const settings=[[0,0],[1,0],[2,0],[0,1],[0,2],[1,1],[2,1],[1,2],[2,2],[3,2],[2,3]];
let total=0, failures=0, zeroLam=0, zeroMu=0, zeroD=0, jSharesK=0;
let signs=new Set(), valuationCases={}, restoredComb=[0,0,0,0], activePhase=0, numericComb=0;
let xCenters=0, reverseCheck=0, zeroCarriers={U:0,F:0};
function FourierComb(y1,t1,y2,t2,a) {
  // Actual finite periodic y mean weights; compare amplitudes and signs
  // for singleton and double neutral means with the common period T.
  const T=t1*t2, y0=crt(y1,t1,y2,t2), mask=[0,1,2,3];
  const ang=u=>-2*Math.PI*Number(mod(a*u,T))/Number(T);
  for(const m of mask) {
    let re=0,im=0;
    for(let u=0n;u<T;u++){
      const wt=((m&1)?1/Number(t1):+(mod(u,t1)===y1))*
               ((m&2)?1/Number(t2):+(mod(u,t2)===y2));
      re+=wt*Math.cos(ang(u));im+=wt*Math.sin(ang(u));
    }
    const f=((m&1)?t1:1n)*((m&2)?t2:1n), target=+div(a,f);
    ck(Math.hypot(re-target*Math.cos(ang(y0)), im-target*Math.sin(ang(y0)))<1e-9,
       "finite normalized y comb with the negative signed phase");
    numericComb++;
  }
}
function checkX(r,p,x0,eps,h) {
  const Q=r*p, s=[0,0,0,0,0], t=s.slice();
  for(let x=0n;x<Q;x++) {
    const ir=+(mod(x-x0,r)===0n),ip=+(mod(x-x0,p)===0n);
    const angle=-2*Math.PI*Number(mod(eps*h*x,Q))/Number(Q);
    const w=[1,ir,ip,ir*ip,(ir-1/Number(r))*(ip-1/Number(p))];
    for(let i=0;i<5;i++){s[i]+=w[i]*Math.cos(angle);t[i]+=w[i]*Math.sin(angle);}
  }
  for(let i=0;i<3;i++) ck(Math.hypot(s[i],t[i])<1e-8,"three original x means");
  ck(Math.hypot(s[3]-s[4],t[3]-t[4])<1e-8,"two exact x centers");
  xCenters++;
}
for(let it=0;it<105000;it++){
  const ps=primes.slice(),[r,p,t1,t2]=Array.from({length:4},()=>ps.splice(rn(ps.length),1)[0]);
  const [vp,vt]=settings[rn(settings.length)];
  const j=base[rn(base.length)]*p**BigInt(vp)*t2**BigInt(vt),
        Q=r*p,T=t1*t2,P=p*t2,N=Q*T,c=j*P,A=As[rn(As.length)];
  if(gcd(j,r*t1)!==1n || gcd(A,N)!==1n || c>1000000000n)continue;
  const k=(rn(2)?1n:-1n)*BigInt(1+rn(4)), eps=rn(2)?1n:-1n;
  if(gcd(k,A)!==1n)continue;
  const ik=inv(k,P);
  let la,mu;
  if(it%7===0 && j===1n) {
    la=0n;
    const z=mod(eps*j*ik,c);
    const b=mod(A*inv(r*t1*z,c),c);
    mu=r*b+(BigInt(rn(31))-15n)*j*t2;
  } else if(it%9===0) {
    la=rnBig(c)+(BigInt(rn(7))-3n)*c;
    mu=rnBig(j*t2)+(BigInt(rn(63))-31n)*j*t2;
  } else {
    const z=rnBig(c);
    if(gcd(z,c)!==1n)continue;
    const b=mod(A*inv(r*t1*z,c),c);
    la=z-eps*j*ik+(BigInt(rn(7))-3n)*c;
    mu=r*b+(BigInt(rn(63))-31n)*j*t2;
  }
  const z=mod(la+eps*j*ik,c), L=la*k+eps*j;
  const unit=gcd(z,c)===1n;
  const unit2=gcd(la,j)===1n&&gcd(L,P)===1n;
  ck(unit===unit2,"raw unit includes all repeated prime powers");
  if(!unit)continue;
  const b=mod(A*inv(r*t1*z,c),c), pass=div(mu-r*b,j*t2);
  const n=t1*mu,D=n*la-A;
  const pass2=div(D,j)&&div(D/j*k+eps*n,t2);
  ck(pass===pass2,"full mu class on all valuations");
  if(!pass){failures++;continue;}
  const l=(mu-r*b)/(j*t2),n0=mod(A*inv(la,j),j),e0=(la*n0-A)/j;
  ck(div(n0-n,j),"integer y");
  const y=(n0-n)/j,C0=e0*k+eps*n0;
  const Y1=mod(n0*inv(j,t1),t1),Y2=mod(C0*inv(L,t2),t2);
  const X1=mod(n0*inv(j,r),r),X2=mod(C0*inv(L,p),p);
  const y0=crt(Y1,t1,Y2,t2),x0=crt(X1,r,X2,p);
  ck(div(y-y0,T) && div(x0-y-T*l,Q),"original phase residues all valuations");
  ck(div(n*z-A-j*T*l*z,c),"literal parent completed congruence");
  if(it%113===0) {
    FourierComb(Y1,t1,Y2,t2,BigInt(rn(127))-63n);
    checkX(r,p,x0,eps,1n);
    checkX(r,p,x0,eps,-1n);
  }
  // Each actual passive progression gets exactly the old Q measure,
  // then gives the old phase on exactly the appropriate m_s mark.
  const h=(rn(2)?1n:-1n)*BigInt(1+rn(Number(r<p?r:p)-1));
  for(const a of [0n,BigInt(rn(109))-54n,t1*(BigInt(rn(49))-24n),
                 t2*(BigInt(rn(39))-19n),T*(BigInt(rn(19))-9n)]){
    const m=eps*h*T+Q*a;
    if(m<=0n)continue;
    signs.add([eps, h<0n?-1n:1n,k<0n?-1n:1n,la<0n?-1n:la===0n?0n:1n].join(","));
    ck(div(m*n0-eps*h*x0*j*T-a*y0*j*Q-m*b*r*t1,j*N),
       "signed x/y reversal reproduces original b*m/c");
    activePhase++;
    for(let mask=0;mask<4;mask++){
      const d=((mask&1)?t1:1n)*((mask&2)?t2:1n);
      ck(div(m,d)===div(a,d),"true neutral left mark");
      const step=T/d;
      ck((N/step)/d===Q,"each mean keeps original Jacobian Q");
      if(!div(a,d))continue;
      const aa=a/d,yy=mod(y0,step);
      ck(div(a*y0-aa*yy*d,T),"exact lifted phase on passive mean");
      restoredComb[mask]++;
    }
  }
  if(!la)zeroLam++;
  if(gcd(k,j)>1n)jSharesK++;
  if(it%61===0) {
    // Verify genuine artificial failures after changing one y-prime,
    // rather than dropping zero frequencies from the mean rows.
    for(const yTest of [0n,1n,-1n,y0,y0+t1,y0+t2,y0+T]){
      const nt=n0-j*yTest,yt1=div(j*yTest-n0,t1),
            yt2=div(L*yTest-C0,t2);
      ck(yt1===div(nt,t1)&&yt2===div(((nt*la-A)/j)*k+eps*nt,t2),"mean rows no deleted cut");
      if(yt1 || yt2) {
        if(nt===0n)zeroMu++;
        if(nt*la===A)zeroD++;
      }
      if((j*x0-n0)===0n)zeroCarriers.U++;
      if((L*x0-C0)===0n)zeroCarriers.F++;
      reverseCheck++;
    }
  }
  const vkey=vp+","+vt;
  valuationCases[vkey]=(valuationCases[vkey]||0)+1;
  total++;
}
{
  // Artificial zero D occurs in the double passive row only, not an active
  // outer t1 or t2 hit; this witness still satisfies every raw z_Kl unit gate.
  const A=209n,la=11n,j=17n,k=2n,L=la*k+j,t1=23n,t2=29n,p=7n;
  const n0=mod(A*inv(la,j),j),n=19n,y=(n0-n)/j,e0=(n0*la-A)/j,C0=e0*k+n0;
  ck(gcd(la,j)===1n&&gcd(L,p*t2)===1n&&n*la===A&&!div(n,t1)&&
     !div(y*L-C0,t2),"retained pure double passive D=0");
  zeroD++;
}
{
  // The t2-passive row can contain mu=0; the exact x sum keeps U=0
  // when the p factor is passive there. No divisor of a zero is taken.
  const A=209n,j=11n,la=1n,k=2n,p=7n,t1=23n,t2=29n,L=la*k+j,
        n0=mod(A*inv(la,j),j),e0=(n0*la-A)/j,C0=e0*k+n0;
  ck(gcd(L,p*t2)===1n&&n0===0n&&div(n0,t1)&&!div(C0,t2)&&!div(C0,p),
     "passive artificial zero mu and U");
  zeroMu++;zeroCarriers.U++;
}
{
  // Genuine passing y primes can still have an artificial x with W(x)=0
  // when the r factor is passive: the full identity retains it.
  const A=209n,j=17n,k=2n,la=1n,n=1127n,p=5n,r=23n,t1=7n,t2=13n;
  const n0=mod(A*inv(la,j),j),y=(n0-n)/j,L=la*k+j,e0=(n0*la-A)/j,C0=e0*k+n0;
  ck(div(n,t1)&&div(L*y-C0,t2)&&gcd(L,p*t2)===1n&&div(C0,L)
     &&!div(j*(C0/L)-n0,r),"passive artificial x-side F=0");
  zeroCarriers.F++;
}
ck(Object.keys(valuationCases).length===settings.length && total>=5000,"full raw coverage");
ck(failures>100 && zeroLam>0 && jSharesK>0 && activePhase>15000 && numericComb>100,
  "both CRT directions, λ=0, k sharing j and signed reversal");
ck(restoredComb[1]>3000 && restoredComb[2]>3000 && restoredComb[3]>3000,
   "both singleton means and double mean");
const den=2000000;
const maxima={};
for(const s of [147645,147655]){
  const sig=s*2;
  const endpoint=3*sig-den/2;
  // theta/2 = 7/128; multiply via a denominator divisible by 128.
  maxima[s]=[(endpoint*8+7*(den*8/128)),den*8];
  ck(maxima[s][0]<0,"strict actual B-local true-mark budget");
}
ck(maxima[147655][0]===-37560,"worst exact corner -4695/2000000");
console.log({total,failures,zeroLam,zeroMu,zeroD,jSharesK,activePhase,numericComb,xCenters,
  restoredComb,valuationCases,reverseCheck,zeroCarriers,signedTypes:signs.size,maxima});
