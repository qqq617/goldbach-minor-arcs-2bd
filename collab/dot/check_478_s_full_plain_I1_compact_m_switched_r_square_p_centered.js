// Finite CRT and periodized real h transform (trigonometric check).
// The continuous Schwartz identity is proved by ordinary AP Poisson in the note.
const assert=(c,m)=>{if(!c)throw Error(m);};
const mod=(a,n)=>((a%n)+n)%n;
const gc=(a,b)=>b===0?Math.abs(a):gc(b,a%b);
function inv(a,n){
 let x=mod(a,n),y=n,s=1,t=0;
 while(y!==0){const q=Math.floor(x/y);[x,y]=[y,x-q*y];[s,t]=[t,s-q*t];}
 assert(x===1,"nonunit");return mod(s,n); 
}
let rows=0,uv=0,passive0=0,repeated=0,hChecks=0;
for(const [r,p,t1,t2] of [[5,7,11,13],[7,11,5,13],[11,17,5,7]]) {
 const Q=r*p,T=t1*t2,P=p*t2,R=r*t1;
 for(const A of [2,4,8,17,23,29])if(gc(A,Q*T)===1)
 for(const j of [1,2,4,p,p*p,t2,t2*t2,p*t2])if(gc(j,R)===1)
 for(const x of [1,2,3,5,7])if(gc(x,j*P)===1)
 for(const eps of [-1,1])for(const k of [-2,-1,1,2])if(gc(k,A*P)===1)
 for(const l of [-15,-2,0,1,5]) {
  const c=j*P,b=mod(A*inv(R*x,c),c),mu=r*b+j*t2*l,la=x-eps*j*inv(k,P);
  const D=t1*mu*la-A,e=D/j,L=la*k+eps*j,C=e*k+eps*t1*mu;
  const ur=mod(t1*mu*inv(j,r),r),up=mod(C*inv(L,p),p),u0=mod(l*T,Q);
  assert(u0%r===ur&&u0%p===up,"CRT bases disagree");
  if(p*p===j||t2*t2===j)++repeated;
  if(ur===0&&up!==0)++passive0; // u=0 appears in inactive p contribution
  let passes=0, active=0,meanC=0,meanS=0,centC=0,centS=0;
  // Nonconstant frequencies at both primes, in the actual h aperture.
  const hvals=[-1,1,-2,2].filter(h=>Math.abs(h)<Math.min(r,p));
  for(let u=ur;u<Q;u+=r){
   const F=u*L-C,flag=mod(F,p)===0?1:0;
   assert(Boolean(flag)===(u===u0),"full pairing not equivalent to single center");
   ++uv;passes+=flag;
   let zC=0,zS=0;
   for(const h of hvals){
     assert(h%p!==0&&h%r!==0&&h!==0,"bad original h");
     const arg=-2*Math.PI*eps*h*u/Q;
     zC+=(1+h/7)*Math.cos(arg);zS+=(1+h/7)*Math.sin(arg);
     ++hChecks;
   }
   meanC+=zC;meanS+=zS;centC+=(flag-1/p)*zC;centS+=(flag-1/p)*zS;
   if(flag)active=zC;
  }
  assert(passes===1&&Math.abs(meanC)+Math.abs(meanS)<1e-11,"nonzero local mean");
  let activeS=0;for(const h of hvals)activeS+=(1+h/7)*Math.sin(-2*Math.PI*eps*h*u0/Q);
  assert(Math.abs(centC-active)+Math.abs(centS-activeS)<1e-11,"phase centering differs");
  ++rows;
 }
}
assert(repeated>0&&passive0>0,"missing repeated and artificial zero profiles");
console.log({rows,uv,passive0,repeated,hChecks});
