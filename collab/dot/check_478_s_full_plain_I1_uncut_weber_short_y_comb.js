"use strict";
const abs=a=>a<0n?-a:a;
const mod=(a,q)=>((a%q)+q)%q;
function gcd(a,b){a=abs(a);b=abs(b);while(b)[a,b]=[b,a%b];return a;}
function inv(a,q){
  if(q===1n)return 0n;
  let x=q,y=mod(a,q),u=0n,v=1n;
  while(y){const z=x/y;[x,y]=[y,x-z*y];[u,v]=[v,u-z*v];}
  if(x!==1n)throw Error("nonunit");return mod(u,q);
}
function ck(x,s){if(!x)throw Error(s);}
function divisors(a){const out=[];for(let n=1n;n*n<=a;n++)if(a%n===0n){
    out.push(n);if(n*n!==a)out.push(a/n);
  }return out;
}
let seed=9867613;
function rn(n){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return (seed>>>8)%n;}
const primes=[11n,13n,17n,19n,23n,29n,31n,37n,41n],As=[2310n,2002n,2730n,510n,330n,546n,2026n,1785n,3315n,2530n,1982n];
let native=0,readM=0,hleaf=0,cleanSwap=0,notClean=0,hbad=0,zeros=0,mNo=0;
let sign=new Set(),largerThanOne={a:0,d:0,d0:0,b:0},aboveLevel=0;
for(let it=0;it<180000;it++){
  const ps=primes.slice(),[r,p,t1,t2]=Array.from({length:4},()=>ps.splice(rn(ps.length),1)[0]),
      Q=r*p,T=t1*t2,P=p*t2,R=r*t1,N=Q*T,A=As[rn(As.length)];
  if(gcd(A,N)!==1n)continue;
  let D=divisors(A);const d0=D[rn(D.length)];D=divisors(A/d0);
  const d=D[rn(D.length)],A2=A/(d*d0);
  const a=BigInt(1+rn(11));
  if(gcd(a,A*N)!==1n)continue;
  const eps=rn(2)?1n:-1n,k=a*(rn(2)?1n:-1n)*BigInt(1+rn(6));
  if(gcd(k,A*N)!==1n)continue;
  const H=(r<p?r:p)-1n,h=(rn(2)?1n:-1n)*BigInt(1+rn(Number(H)));
  let b=mod(-eps*a*d*T*h*inv(Q,d0),d0)+(BigInt(rn(25))-12n)*d0;
  if(it%29===0) b=0n;
  const numerator=eps*a*d*T*h+Q*b;
  if(numerator%d0!==0n){mNo++;continue;}
  const m=numerator/d0;
  if(m<=0n)continue;
  const mLit=-eps*m;
  ck((d0*mLit+a*d*T*h)%Q===0n,"literal signed original congruence");
  ck((d0*m-Q*b)%T===0n && (d0*m-eps*a*d*T*h)/Q===b,"exact native y-comb coordinate");
  const yCap=(T-1n)/3n;
  if(abs(b)>yCap)continue;
  const bRead=mod(d0*m*inv(Q,T)+T/2n,T)-T/2n;
  ck(b===bRead,"short signed comb unique modulo T");
  const hRead=(d0*m-Q*bRead)/(eps*a*d*T);
  ck(hRead===h && (d0*m-Q*bRead)%(a*d*T)===0n,"original literal signed h, not a new h");
  const originalH=mod(eps*d0*m*inv(a*d*T,Q)+Q/2n,Q)-Q/2n;
  ck(h===originalH,"same h from original Q-class");
  if(gcd(m,N)===1n)ck(gcd(b,T)===1n,"primitive m arm retains true neutral units");
  if(!b){ck(m%T===0n,"zero comb frequency only in nonunit restored arm");zeros++;}
  if(a===1n&&d===1n&&d0===1n){
    const hp=eps*b,bp=eps*h;
    ck(m===eps*Q*hp+T*bp,"clean exact swapped comb sign and factors");
    ck(t2*p===P&&t1*r===R,"mixed cusp and k phase unchanged after formal swap");
    cleanSwap++;
  } else notClean++;
  for(const bx of divisors(A2)){
    if(m%bx!==0n)continue;
    const mr=m/bx;
    ck((d0*bx*mr-Q*bRead)/(eps*a*d*T)===h,"Hecke injection retains original h counting weight");
    if(gcd(m,N)===1n)ck(gcd(mr,N)===1n,"good inverse Hecke retains original units");
    if(bx>1n)largerThanOne.b++;
    if(mr>a*N)aboveLevel++;
    hleaf++;
  }
  if(a>1n)largerThanOne.a++;
  if(d>1n)largerThanOne.d++;
  if(d0>1n)largerThanOne.d0++;
  sign.add([eps,h<0n?-1:1,b<0n?-1:b>0n?1:0].join(","));
  for(const bTest of [b-1n,b+1n,b+T,b-T,0n]){
    if(bTest===b||abs(bTest)>yCap)continue;
    ck((d0*m-Q*bTest)%T!==0n,"different short coordinate gives wrong m-class");
    hbad++;
  }
  const L=1n+BigInt(rn(10000)),lo=BigInt(rn(70000))+1n,rr=mod(Q*b*inv(d0,T),T);
  let hit=lo+mod(rr-lo,T),count=0n;
  while(hit<lo+L){count++;hit+=T;}
  ck(count<=1n+L/T,"native fixed-comb support endpoint");
  readM++;
  native++;
}
ck(native>1000&&cleanSwap>0&&notClean>500&&hbad>500,"both original chart variants exercised");
ck(sign.size>=6&&zeros>0&&largerThanOne.b>0&&largerThanOne.a>0&&largerThanOne.d>0&&largerThanOne.d0>0,
  "all exact label/axis effects");
const D=4000000;
const bounds=[];
for(const sig of [147645,147655])for(const gg of [27200,28250]) {
  const s=4*sig,g=4*gg,aHalf=400,bHalf=281600;
  const main=3*s-D/2-g/2+bHalf+aHalf;
  const endpoint=5*s/2-D/2-g/2+bHalf;
  ck(main<0&&endpoint<0&&4000<s,"thin actual main and harmless endpoint");
  bounds.push({sig,gg,main,endpoint});
}
ck(Math.max(...bounds.map(x=>x.main))===-540,"exact worst uncut corner -.000135");
console.log({native,readM,hleaf,cleanSwap,notClean,hbad,zeros,mNo,largerThanOne,aboveLevel,
 sign:sign.size,bounds,D});
