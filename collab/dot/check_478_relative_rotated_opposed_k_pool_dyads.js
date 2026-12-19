
'use strict';
function ck(a,s){if(!a)throw Error(s);}
const mod=(a,m)=>((a%m)+m)%m;
const gcd=(a,b)=>{while(b){[a,b]=[b,a%b];}return Math.abs(a);};
function inv(a,m){let x=1,y=0,b=m;a=mod(a,m);while(b){const d=(a-a%b)/b;[a,b]=[b,a-d*b];[x,y]=[y,x-d*y];}ck(a===1,'nonunit');return mod(x,m);}
const mul=(a,b)=>[a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]];
const add=(a,b)=>[a[0]+b[0],a[1]+b[1]];
const e=(a,m)=>[Math.cos(2*Math.PI*mod(a,m)/m),Math.sin(2*Math.PI*mod(a,m)/m)];
const sq=(a)=>a[0]**2+a[1]**2;
function eq(a,b){ck(Math.hypot(a[0]-b[0],a[1]-b[1])<1e-8,'phase');}
let periods=0, sharedR=0, sharedP=0, short=0, long=0,empty=0;
for(const [r,p,t1,t2] of [[7,11,13,17],[11,13,17,19],[13,17,19,23]])
for(const eps of [-1,1])for(const s of [-1,1]) {
 const R=r*t1, P=p*t2, T=t1*t2, Q=r*p, ks=[s,2*s,3*s,4*s];
 const weights=ks.map(k=>e(k+2,7));
 for(const g of [1,2,r,r*r,p,r*p]){
  const d=gcd(g,R),p0=R/d;
  ck(p0>=t1&&gcd(g,T)===1,'actual k period');
  ck(new Set(ks.map(k=>mod(k,p0))).size===ks.length,'signed residues distinct');
  if(g%r===0)sharedR++;
  if(g%p===0)sharedP++;
  for(const [a,em,delta] of [[1,1,1],[2,3,1],[3,10,2],[4,6,3]]) {
   ck(gcd(a*em*delta,Q*T)===1,'all true unit dilations');
   const z=-eps*g*em*a*delta*inv(P,R);
   const kernel=j=>ks.reduce((u,k,idx)=>add(u,mul(weights[idx],e(k*z*j,R))),[0,0]);
   const pack=Array.from({length:p0},(_,j)=>sq(kernel(j)));
   let f=0;for(let j=0;j<p0;j++){eq(kernel(j),kernel(j+p0));f+=pack[j];}
   const mass=weights.reduce((a,b)=>a+sq(b),0);
   ck(Math.abs(f-p0*mass)<1e-8,'exact signed k Parseval');periods++;
   for(const len of [0,1,2,p0-1,p0,p0+3,2*p0+1]){
    let c=0;for(let n=1;n<=len;n++)c+=pack[n%p0];
    ck(c<=Math.min(len*ks.length*mass,(1+len/p0)*p0*mass)+1e-8,'actual short positive list');
    if(len===0)empty++;else if(len<p0)short++;else long++;
   }
  }
 }
}
// denominator 40,000,000.  The two permitted min branches.
const m1=19860000+544000;  //.496500+.0272/2
const m2=14504400+5905800-10000; //.362610+.147645-.000500/2
const max=20283200-Math.min(m1,m2); //.5070800
ck(max===-117000,'exact signed k envelope');
console.log({periods,sharedR,sharedP,short,long,empty,max,denom:40000000});
