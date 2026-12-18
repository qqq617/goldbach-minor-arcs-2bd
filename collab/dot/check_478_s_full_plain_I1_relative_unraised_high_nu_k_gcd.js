'use strict';
const assert = require('node:assert/strict');
const gcd=(a,b)=>{a=Math.abs(a);b=Math.abs(b);while(b)[a,b]=[b,a%b];return a;};
const mod=(a,m)=>((a%m)+m)%m;
const inv=(a,m)=>{for(let j=1;j<m;j++)if(mod(a*j,m)===1)return j;throw Error('nonunit divisor');};
const divs=n=>Array.from({length:n},(_,i)=>i+1).filter(d=>n%d===0);
const mob=n=>{let a=1;for(let p=2;p<=n;p++)if(n%p===0){n/=p;a=-a;if(n%p===0)return 0;}return a;};
const add=(map,x,w)=>{const y=(map.get(x)||0)+w;if(y)map.set(x,y);else map.delete(x);};
const canon=map=>JSON.stringify([...map].sort((a,b)=>a[0]-b[0]));
let rows=0,residues=0,expected=0,higher=0;
for(const R of [35,77,143]) for(const d1 of [1,2,3,6]) if(gcd(d1,R)===1)
for(const gamma of divs(d1)) for(const side of [-1,1]) for(const eps of [-1,1])
for(const L of [2,4,7,10]){
 const ks=Array.from({length:25},(_,i)=>side*(i+3)).filter(k=>k%d1===0&&gcd(k,R)===1);
 for(let v=-35;v<=35;v++) if(v&&gcd(gamma*v,R)===1){
  const nu=gamma*v,a=new Map(),b=new Map();
  for(const k of ks){
   const w=(Math.abs(k)%7)-3,ell=gcd(nu,k);
   if(ell>=L){add(a,mod(-eps*nu*inv(Math.abs(k),R),R),w);expected++;}
   for(const l of divs(Math.abs(nu)).filter(l=>l>=L))
    for(const d of divs(Math.abs(nu)/l)){
     const q=l*d,mu=mob(d);
     if(!mu||k%q)continue;
     const h=gcd(q,gamma),y=v/(q/h),t=k/q;
     assert(Number.isInteger(y));assert.equal(nu/q,gamma/h*y);
     const z=mod(-eps*(gamma/h)*y*inv(Math.abs(t),R),R);
     assert.equal(z,mod(-eps*nu*inv(Math.abs(k),R),R));
     add(b,z,w*mu);residues++;if(h>1)higher++;
    }
  }
  assert.equal(canon(a),canon(b));rows++;
 }
}
// U = 4,000,000 so every displayed exponent and half-slope is integral.
const thetaHalf=218750,loss=9800,half=2000000,Lmin=48000,bPlusLHalf=300000;
let H=-Infinity,M=-Infinity,b0=-Infinity,fourthDebt=-Infinity,n=0;
for(const S of [590580,590620]) for(const G of [108800,113000]){
 for(const ell of [Lmin,G]) for(const b of [0,296000]){
  H=Math.max(H,7*S/2-half-G/2+loss-ell/2-b);
  b0=Math.max(b0,2*b+G-3*S+half);
 }
 // b+ell/2 >= .075, ell in [.012,g], b<=.074. The minimum possible
 // b at fixed ell here is .075-ell/2, with both endpoint bends in range.
 for(const ell of [Lmin,G]){
  const b=bPlusLHalf-ell/2;assert(b>=0&&b<=296000);
  M=Math.max(M,7*S/2-half+thetaHalf+loss-b-ell/2);n++;
 }
 fourthDebt=Math.max(fourthDebt,(G+900)/2-G/2);
}
assert.equal(H,-1430);assert.equal(M,-4280);
assert.equal(b0,933260);assert(b0<1064000);assert.equal(fourthDebt,450);
console.log({rows,residues,expected,higher,maassBoundary:n,holo:H,maass:M,exceptionalHinge:b0,fourthDebt});
