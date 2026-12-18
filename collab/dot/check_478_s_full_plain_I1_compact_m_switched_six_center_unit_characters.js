"use strict";
const abs=x=>x<0n?-x:x;
const mod=(x,m)=>((x%abs(m))+abs(m))%abs(m);
const div=(x,m)=>m!==0n&&x%m===0n;
function gcd(a,b){a=abs(a);b=abs(b);while(b)[a,b]=[b,a%b];return a;}
function inv(a,m) {
  m=abs(m);if(m===1n)return 0n;
  let x=m,y=mod(a,m),b=0n,c=1n;
  while(y){const q=x/y;[x,y]=[y,x-q*y];[b,c]=[c,b-q*c];}
  if(x!==1n)throw Error("nonunit");
  return mod(b,m);
}
function crt(a,q,b,r){return mod(a+q*mod((b-a)*inv(q,r),r),q*r);}
function ck(x,s){if(!x)throw Error(s);}
let seed=50187571;
function rn(n){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return (seed>>>8)%n;}
const prime=[5n,7n,11n,13n,17n,19n,23n];
const As=[101n,121n,137n,209n,218n,221n,293n,317n,301n,333n,391n,521n,913n,990n,1231n,1729n];
const Js=[1n,1n,2n,3n,4n,11n,17n,23n,31n];
const valuations=[[0,0],[0,1],[1,0],[0,2],[2,0],[2,1],[1,2],[1,1],[2,2],[3,2],[2,3]];
let passed=0, rejected=0, rawUnits=0, zeroLam=0, sharedJk=0, activePhase=0, topComb=0;
let finiteLocal={affine:0,unit:0,oneHole:0,twoHoles:0,character:0};
let chart={},sigSet=new Set(),nonintegerPassiveMu=0,mirror=0,normalizedMu=0,ordinaryZeros=0;
function phase(u,c){return -2*Math.PI*Number(mod(u,c))/Number(c);}
function runComb(c,lam,n,P,p,t2) {
  for (const d of [1n,p,t2,P]) {
    const step=c/d;
    let x=0,y=0;
    for(let b=0n;b<d;b++){
      const ang=phase((lam+b*step)*n,c);
      x+=Math.cos(ang)/Number(d);y+=Math.sin(ang)/Number(d);
    }
    const a=phase(lam*n,c), g=+div(n,d);
    ck(Math.hypot(x-g*Math.cos(a),y-g*Math.sin(a))<1e-9,
       "literal right top-digit mean with signed phase");
    topComb++;
  }
}
function pCharacters(q) {
  for(let g=2n;g<q;g++){
    const out=new Map();let a=1n;
    for(let j=0;j<Number(q-1n);j++){out.set(a,j);a=mod(g*a,q);}
    if(BigInt(out.size)===q-1n)return out;
  }
  throw Error("prime cyclic unit");
}
const characterLogs=new Map(prime.map(q=>[q,pCharacters(q)]));
function local(q,j,lam,k,eps,A,n0,e0) {
  const ik=inv(k,q),z0=mod(lam+j*eps*ik,q),L=lam*k+eps*j,C0=e0*k+eps*n0;
  const table=[];
  for(let d=0n;d<q;d++) {
    const v=eps*ik+d,z=mod(lam+j*v,q);
    if(z) table.push([d,mod((e0+n0*v)*inv(z,q),q)]);
  }
  for(let w=0n;w<q;w++) {
    let v=0n;
    for(const[d,a]of table) v+=(q*BigInt(d===0n)-1n)*(q*BigInt(a===w)-1n);
    if(div(j,q)){
      ck(v===q*q*BigInt(div(w*L-C0,q))-q,"true affine full-prime center");
      finiteLocal.affine++;
    } else {
      const zUnit=z0!==0n, wUnit=!div(n0-j*w,q);
      const hit=(zUnit&&wUnit&&div(w*L-C0,q));
      const M=zUnit&&wUnit ? (q-1n)*BigInt(hit)-1n : 0n;
      const R=(q*BigInt(zUnit)-(q-1n))*(q*BigInt(wUnit)-(q-1n));
      ck((q-1n)*v===q*q*M+R,"exact unit-centered plus rank-one normalization");
      const s=mod(z0*(n0-j*w)*inv(A,q),q), zz=characterLogs.get(q);
      let rr=0,ii=0;
      if(s!==0n){
        const log=zz.get(s);
        for(let a=1;a<Number(q-1n);a++){
          const theta=2*Math.PI*a*log/Number(q-1n);
          rr+=Math.cos(theta);ii+=Math.sin(theta);
        }
      }
      ck(Math.hypot(rr-Number(M),ii)<1e-8,"literal nonprincipal character expansion");
      finiteLocal.character++;
      if(zUnit&&wUnit){ck(R===1n,"both units rank one");finiteLocal.unit++;}
      else if(zUnit||wUnit){ck(R===-(q-1n),"single hole rank one");finiteLocal.oneHole++;}
      else {ck(R===(q-1n)**2n&&div(L,q)&&div(n0-j*w,q),"joint hole with real divisor");finiteLocal.twoHoles++;}
    }
  }
}
for(let it=0;it<78000;it++){
  const ps=prime.slice(),[r,p,t1,t2]=Array.from({length:4},()=>ps.splice(rn(ps.length),1)[0]);
  const [vp,vt]=valuations[rn(valuations.length)],j=Js[rn(Js.length)]*p**BigInt(vp)*t2**BigInt(vt);
  const Q=r*p,T=t1*t2,P=p*t2,N=Q*T,c=j*P,A=As[rn(As.length)];
  if(gcd(j,r*t1)!==1n||gcd(A,N)!==1n||c>1000000000n)continue;
  const k=(rn(2)?1n:-1n)*BigInt(1+rn(4)),eps=rn(2)?1n:-1n;
  if(gcd(k,A)!==1n)continue;
  const ik=inv(k,P);
  let la=BigInt(rn(Number(c)))+c*(BigInt(rn(7))-3n);
  if(j===1n&&it%4===0)la=0n;
  if(gcd(la,j)!==1n)continue;
  const d=BigInt(rn(Number(P))),v=eps*ik+d,z=mod(la+j*v,c);
  const n0=mod(A*inv(la,j),j),e0=(la*n0-A)/j, L=la*k+eps*j,C0=e0*k+eps*n0;
  ck((gcd(z,c)===1n)===(mod(la+j*v,p)!==0n&&mod(la+j*v,t2)!==0n),
    "d-only complete unit test for both faces");
  if(it%35===0){local(p,j,la,k,eps,A,n0,e0);local(t2,j,la,k,eps,A,n0,e0);}
  if(gcd(z,c)!==1n)continue;
  rawUnits++;
  const b=mod(A*inv(r*t1*z,c),c);
  let mu=r*b+j*t2*(BigInt(rn(63))-31n);
  if(it%11===0)mu++;
  const n=t1*mu,y=(n0-n)/j;
  const pass=div(mu-r*b,j*t2), num=e0+n0*v,den=la+j*v;
  const allowed=div(n0-n,j)&&div(num-y*den,t2);
  ck(pass===allowed,"literal left μ class after free d top digit");
  if(!pass){rejected++;continue;}
  const l=(mu-r*b)/(j*t2);
  const gy=mod(num*inv(den,t2),t2),gx=mod(num*inv(den,p),p);
  const y0=crt(mod(n0*inv(j,t1),t1),t1,gy,t2),x0=crt(mod(n0*inv(j,r),r),r,gx,p);
  ck(div(y-y0,T)&&div(x0-y-T*l,Q),"full raw y and h-AP with free d");
  const yNonInt=y+1n;
  if(!div(n0-j*yNonInt,t1))nonintegerPassiveMu++;
  const h=(rn(2)?1n:-1n)*BigInt(1+rn(Number(r<p?r:p)-1));
  const a=BigInt(rn(91))-45n,m=eps*h*T+Q*a;
  ck(div(m*n0-eps*h*x0*j*T-a*y0*j*Q-m*b*r*t1,j*N),
     "raw m and signed h reconstruction after free d");
  activePhase++;
  const lambda0=z-eps*j*ik;
  if(it%53===0){
    runComb(c,lambda0,BigInt(rn(Number(P)*3))-P,P,p,t2);
    runComb(c,lambda0,BigInt(rn(13))*P,P,p,t2);
  }
  for(const f of [1n,p,t2,P]){
    if(!div(d*f,P))continue;
    const nRight=f*BigInt(1+rn(60));
    ck(div((la-lambda0)*nRight,c),"literal original k phase after selected n mask");
    normalizedMu++;
  }
  for(const w of [x0,y0,0n,1n,-1n]) {
    const V=j*w-n0,W=L*w-C0;
    ck(j*W===L*V+A*k,"integer affine-product carrier");
    if(div(j,A))mirror++;
    if(V===0n)ck(div(A,j)&&w===0n,"actual V zero");
    if(W===0n&&L!==0n){ck(div(A*j,L),"exact W zero recovery");ordinaryZeros++;}
  }
  if(la===0n){ck(j===1n,"literal λ=0 includes j=1 only");zeroLam++;}
  if(gcd(j,k)>1n)sharedJk++;
  const key=vp+","+vt;
  chart[key]=(chart[key]||0)+1;
  sigSet.add([eps,k<0n?-1:1,la<0n?-1:la>0n?1:0,mu<0n?-1:1].join(","));
  passed++;
}
{
  // Three real artificial zero patterns in the centered input.
  const j=11n,la=1n,k=2n,A=209n,e0=-19n,n0=0n,L=la*k+j,C=e0*k+n0;
  ck(j*0n-n0===0n&&div(A,j)&&0n*L-C!==0n,"V zero keeps nonzero W");
  ordinaryZeros++;
}
{
  const j=17n,la=1n,k=2n,A=209n,n0=mod(A,j),e0=(n0-A)/j,L=la*k+j,C=e0*k+n0;
  ck(div(C,L)&&div(A*j,L),"W zero fixes one address and a divisor L");
  const x=C/L;
  ck(j*x-n0!==0n&&j*(x*L-C)===L*(j*x-n0)+A*k,"W zero keeps nonzero V");
  ordinaryZeros++;
}
{
  // Cross V/W-zero has one common j and k, but independent x and y.
  const j=17n,la=1n,k=2n,A=17n*19n,n0=0n,e0=-19n,L=19n,C=e0*k;
  ck(0n===j*0n-n0&&(-2n)*L-C===0n&&div(A,j)&&div(A*j,L),"actual cross artificial zeros");
  ordinaryZeros++;
}
ck(passed>10000&&rejected>500&&Object.keys(chart).length===valuations.length,"actual shared valuations and raw converse");
ck(zeroLam>0&&sharedJk>0&&finiteLocal.twoHoles>0&&nonintegerPassiveMu>0&&topComb>100,"all necessary alternative axes");
const den=2000000;
let corners=[];
for(const sig of [147645,147655])for(const g of [27200,28250]){
  const J=den/2+g-sig-2000,sigInt=2*sig,gInt=2*g;
  const Vzero=-J+2000,Wzero=-gInt+2000,rank=-sigInt,shared=-sigInt+2000;
  ck(Math.max(Vzero,Wzero,rank,shared)<0,"native strict zero/centre budget");
  corners.push({J,Vzero,Wzero,rank,shared});
}
ck(Math.min(...corners.map(c=>c.J))===877545,"literal least J exponent .4387725");
console.log({passed,rejected,rawUnits,zeroLam,sharedJk,activePhase,topComb,
  finiteLocal,chart,nonintegerPassiveMu,normalizedMu,ordinaryZeros,signedTypes:sigSet.size,corners,den});
