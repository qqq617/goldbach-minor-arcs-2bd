"use strict";
const mod=(a,q)=>(a%q+q)%q;
function gcd(a,b){a=Math.abs(a);b=Math.abs(b);while(b)[a,b]=[b,a%b];return a;}
function inv(a,q){for(let z=0;z<q;z++)if(mod(a*z,q)===1)return z;throw Error("nonunit");}
const ok=(v,m)=>{if(!v)throw Error(m)};
const e=(x,q)=>{const t=2*Math.PI*mod(x,q)/q;return[Math.cos(t),Math.sin(t)];};
const mul=(a,b)=>[a[0]*b[0]-a[1]*b[1],a[1]*b[0]+a[0]*b[1]];
const sc=(a,x)=>[a[0]*x,a[1]*x];
const add=(a,b)=>{a[0]+=b[0];a[1]+=b[1];};
const near=(a,b)=>Math.hypot(a[0]-b[0],a[1]-b[1])<1e-8;
const r=2,p=3,t1=5,t2=7,Q=r*p,T=t1*t2,N=Q*T,R=r*t1,P=p*t2;
const ir=P*inv(P,R),iq=T*inv(T,Q),hs=[-4,-1,2,5],ws=[2,-1,3,-2],U=[1,5];
const cP=(v,p)=>v%p===0?p-1:-1;
function divs(n){const d=[];for(let i=1;i*i<=n;i++)if(n%i===0){d.push(i);if(i*i!==n)d.push(n/i);}return d;}
let lifts=0,crt=0,zeros=0,trans=0,phases=0,empty=0,diagonal=0;
for(const A of [11,13,121,143,1859,20449])for(const C of divs(A))for(const d of divs(C))
for(const k of [-17,11])for(const s of [-1,1]){
 const E=A/C;
 for(const u of U){
  const b=mod(inv(d,N)*(-s*k*C*ir+E*u*iq),N);let passes=0;
  for(let a=-N+1;a<=0;a++){
   const n=d*a,n1=n+s*k*C;
   const fire=(n-E*u)%p===0&&(n1-E*u)%r===0&&n%t2===0&&n1%t1===0;
   ok(fire===(mod(a,N)===b),"one axis CRT lift");lifts++;if(fire)passes++;
  }
  ok(passes===1,"one CRT hit");crt++;
 }
 for(const l of [-21,-7,-5,-1,0,1,2,5,7,11,13]){
  const got=[0,0],H=hs.reduce((v,h,i)=>{
   const arg=s*h-l*E*inv(d*T,Q);
   return v+ws[i]*cP(arg,r)*cP(arg,p)/Q;
  },0),m=C*l/d;
  for(const u of U){
   let K=[0,0];for(let i=0;i<hs.length;i++)add(K,sc(e(-s*hs[i]*u,Q),ws[i]/Q));
   const b=mod(inv(d,N)*(-s*k*C*ir+E*u*iq),N);
   const exp1=mod(+l*b,N);
   const exp2=mod(-s*k*m*inv(P,R)*N/R+l*E*inv(d*T,Q)*u*N/Q,N);
   ok(exp1===exp2,"positive k axis phase and signed h");phases++;
   for(let a=-N+1;a<=0;a++){
    const n=d*a,n1=n+s*k*C;
    if((n-E*u)%p!==0||(n1-E*u)%r!==0)continue;
    const z=(Number(n%t2===0)-1/t2)*(Number(n1%t1===0)-1/t1);
    add(got,sc(mul(K,e(+l*a,N)),z));
   }
  }
  if(l>0&&gcd(l,T)===1){
    ok(m===A/(E*d)*l&&A*m*d===C*C*E*l,"termwise axis versus diagonal scale");
    diagonal++;
  }
  const want=gcd(l,T)===1?sc(e(-s*k*m*inv(P,R),R),H):[0,0];
  ok(near(got,want),"full finite axis transform without extra N");trans++;
  if(gcd(l,T)>1)zeros++;
 }
 for(const W of [1,3,13,50,101]){
  const step=C/d,n=Math.floor(2*W/step);
  ok(n<=2*W*d/C,"positive-multiple endpoint");
  if(step>2*W){ok(n===0,"true empty m endpoint");empty++;}
 }
}
const denominator=4_000_000;
const max=-denominator+4*590_620+2000+1450+4000+4000+2000;
ok(max===-1624070&&max<-(.405*denominator),"exact axis exponent");
console.log({lifts,crt,zeros,trans,phases,empty,diagonal,max,denominator});