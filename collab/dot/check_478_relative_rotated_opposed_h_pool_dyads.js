
'use strict';
function ck(a,s){if(!a)throw Error(s);}
const mod=(a,m)=>((a%m)+m)%m;
const gcd=(a,b)=>{while(b){[a,b]=[b,a%b];}return Math.abs(a);};
function inv(a,m){let x=1,y=0,b=m;a=mod(a,m);while(b){const d=(a-a%b)/b;[a,b]=[b,a-d*b];[x,y]=[y,x-d*y];}ck(a===1,'nonunit');return mod(x,m);}
const mul=(a,b)=>[a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]];
const scl=(a,s)=>[a[0]*s,a[1]*s];
const tab=new Map();
function kl(a,b,m){
 if(!tab.has(m)){
  let t=[];for(let j=0;j<m;j++)if(gcd(j,m)===1)t.push([j,inv(j,m)]);
  const trig=Array.from({length:m},(_,j)=>[Math.cos(2*Math.PI*j/m),Math.sin(2*Math.PI*j/m)]);
  tab.set(m,[t,trig]);
 }
 let real=0,im=0;const [u,trig]=tab.get(m);
 for(const [j,r] of u){const [x,y]=trig[mod(a*j+b*r,m)];real+=x;im+=y;}
 return [real,im];
}
function eq(a,b){ck(Math.hypot(a[0]-b[0],a[1]-b[1])<1e-8,'CRT Kloosterman');}

const add=(a,b)=>[a[0]+b[0],a[1]+b[1]];
const e=(a,m)=>[Math.cos(2*Math.PI*mod(a,m)/m),Math.sin(2*Math.PI*mod(a,m)/m)];
const sq=(a)=>a[0]**2+a[1]**2;
let signs=0,periods=0,shared1=0,shared2=0,short=0,long=0,endpoint=0;
for(const [r,p] of [[3,5],[5,7],[7,11],[11,13]])for(const eps of [-1,1]){
 const Q=r*p, hs=[];
 for(let h=1-Math.min(r,p);h<Math.min(r,p);h++)if(h&&gcd(h,Q)===1)hs.push([h,e(h+3,7)]);
 const bfn=z=>{
  let x=[0,0];
  for(let u=0;u<Q;u++)if(gcd(u,Q)===1){
   const phases=hs.reduce((s,[h,a])=>add(s,mul(a,e(-eps*h*u,Q))),[0,0]);
   x=add(x,mul(phases,e(-z*inv(u,Q),Q)));
  }
  return scl(x,1/Q);
 };
 const all=Array.from({length:Q},(_,z)=>bfn(z));
 for(const q of [r,p]){
  const other=Q/q;
  for(let n=0;n<other;n++){
   let x=[0,0];for(const [h,a] of hs)x=add(x,mul(a,kl(-eps*h*inv(q,other),-n,other)));
   eq(all[q*n],scl(x,-1/Q));signs++;
  }
 }
 eq(all[0],scl(hs.reduce((s,[h,a])=>add(s,a),[0,0]),1/Q));
 for(const g of [1,r,p,Q,2*r,2*Q]){
  const R=gcd(g,Q), q0=Q/R;
  let total=0;
  for(let n=0;n<q0;n++)total+=sq(all[mod(g*n,Q)]);
  const H=hs.length;
  const bound=R<Q?2*H/(R*R):H*H/(Q*Q);
  ck(total<=bound+1e-8,'full exact Parseval / shared bounds');periods++;
  if(R>1&&R<Q)shared1++;
  if(R===Q)shared2++;
  for(const bs of [1,2,11,19])if(gcd(bs,q0)===1)
  for(const N of [0,1,2,q0-1,q0,q0+1,2*q0+3]){
   let t=0;
   for(let j=1;j<=N;j++)t+=sq(all[mod(g*bs*j,Q)]);
   ck(t<=bound*(1+N/q0)+1e-8,'first and last nonzero progression');
   if(N===0)endpoint++;
   else if(N<q0)short++;
   else long++;
  }
 }
}
// Exponent units 1/(8*10^7), test independent vertices and two min branches.
const base=40566400; // .5070800
const part1=34920000+5905800; // .436500+.147645/2
const part2=29000000+11811600-11000; // .362500+.147645-.000275/2
const max=base-Math.min(part1,part2);
ck(max===-234200,'exact conservative h-gained margin');
console.log({signs,periods,shared1,shared2,short,long,endpoint,max,denom:80000000});
