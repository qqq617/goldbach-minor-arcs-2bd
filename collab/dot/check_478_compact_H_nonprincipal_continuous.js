"use strict";
const mod=(x,p)=>(x%p+p)%p;
function logs(p){for(let g=2;g<p;g++){let l=Array(p).fill(-1),x=1;for(let j=0;j<p-1;j++,x=mod(x*g,p))l[x]=j;if(l.slice(1).every(n=>n>=0))return l;}throw Error("generator");}
function exp(x){return [Math.cos(2*Math.PI*x),Math.sin(2*Math.PI*x)];}
function add(x,y){x[0]+=y[0];x[1]+=y[1];}
function mul(x,y){return [x[0]*y[0]-x[1]*y[1],x[0]*y[1]+x[1]*y[0]];}
function close(x,y){return Math.hypot(x[0]-y[0],x[1]-y[1])<1e-8;}
function sc(x,a){return [a*x[0],a*x[1]]}
let pairs=0,drops=0,full=0,pools=0,gram=0,swap=0;
for(const [r,t1] of [[3,5],[5,7],[7,11],[11,17]]){
 let total=0,drop=0;
 for(let cr=1;cr<r-1;cr++)for(let ct=1;ct<t1-1;ct++){
  for(let er=0;er<r-1;er++)for(let et=0;et<t1-1;et++){
   const a=[mod(er+cr,r-1),mod(et+ct,t1-1)];
   const b=[mod(er-cr,r-1),mod(et-ct,t1-1)];
   if(mod(a[0]-b[0],r-1)!==mod(2*cr,r-1)||mod(a[1]-b[1],t1-1)!==mod(2*ct,t1-1))throw Error("character orientation");
   if(a.every(Boolean)&&b.every(Boolean))full++;else{drops++;drop++;}
   pairs++;total++;
  }
 }
 const exact=(r-2)*(r-1)*(t1-2)*(t1-1);
 if(total!==exact||drop>2*(r-2)*(t1-2)*(r+t1-2))throw Error("drop density");
}
for(const p of [3,5,7,11,17,19,23]){
 const n=p-1,L=logs(p),tau=[];
 for(let j=0;j<n;j++){let z=[0,0];for(let x=1;x<p;x++)add(z,exp(L[x]*j/n+x/p));tau.push(z);}
 let mad=0;
 for(let eta=0;eta<n;eta++){
  const total=[0,0];
  for(let c=1;c<n;c++){
   const a=mod(eta+c,n),b=mod(-eta+c,n);
   if(!a||!b)continue;
   add(total,sc(mul(mul(tau[n-c],tau[n-c]),mul(tau[a],tau[b])),1/(p*n)));
  }
  if(!eta&&!close(total,[p*(p-2)/(p-1),0]))throw Error("spherical local mass");
  if(eta&&Math.hypot(total[0]+1,total[1])>(2*Math.sqrt(p)+1)/(p-1)+1e-9)throw Error("nonprincipal local bound");
  mad+=Math.hypot(...total);pools++;
 }
 if(mad>5*p)throw Error("aggregate local density");
 // Young local old two vectors at a true complement prime. The normalized
 // off-diagonal transforms by the unit twist; inverse (1,p) does the same.
 for(const phase of [0,.23,1.9,2.65])for(const angle of [.1,.27,1.37,Math.PI]){
  const A=2*Math.cos(phase)/(Math.sqrt(p)*(1+1/p)),chi=exp(angle);
  const f=sc(chi,A),detF=1-f[0]*f[0]-f[1]*f[1],g=-A/(1-A*A),ifp=sc(f,-1/detF);
  if(!close(ifp,sc(chi,g)))throw Error("old inverse phase");
  gram++;
 }
}
for(const q0 of [9,25,49,225])for(const x of [1,2,3,5,6,10,15,30]) {
 const q=q0*30,z=30/x;
 // a_x W_q equals x (W_{q0} a_{30/x}), before determinant-one normalization.
 const direct=[0,-x,q,0],other=[0,-x,x*q0*z,0];
 if(direct.some((v,j)=>v!==other[j])||x*q!==x*x*q0*z)throw Error("Fricke swap");
 swap++;
}
const den=4000000,xiMin=2000000-2*147655-2*40000-2550;
const fullCorner=8*147655+4000-xiMin+14800;
const poolCorner=fullCorner-4*147655;
if(xiMin!==1622140||fullCorner!==-422100||poolCorner!==-1012720)throw Error("exponents "+xiMin+" "+fullCorner+" "+poolCorner);
const result={pairs,drops,full,pools,gram,swap,den,xiMin,fullCorner,poolCorner};
if(typeof text==="function")text(result);else console.log(result);
