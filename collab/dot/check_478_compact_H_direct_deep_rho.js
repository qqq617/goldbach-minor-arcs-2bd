// Exact ordinary natural-dual arithmetic and exponent corners for direct deep rho.
const mod=(a,m)=>(a%m+m)%m;
function gcd(a,b){a=Math.abs(a);b=Math.abs(b);while(b){let c=a%b;a=b;b=c;}return a;}
function inv(a,b){let r=mod(a,b),s=b,x=1,y=0;while(s){let q=Math.floor(r/s),t=r-q*s,u=x-q*y;r=s;s=t;x=y;y=u;}if(r!==1)throw Error("nonunit");return mod(x,b);}
const ok=(x,m)=>{if(!x)throw Error(m);};
let Lcases=0,primeUnitL=0,axisRejected=0,kcases=0,parseval=0,normEq=0,negativeK=0;
for(const [r,p,t1,t2] of [[3,5,7,11],[7,11,3,5],[11,17,23,29],[19,23,11,31]]){
 const Q=r*p,T=t1*t2,R=r*t1,P=p*t2,N=Q*T;
 for(const eps of [-1,1]){
  const seen=new Set;
  for(let h=1-Math.min(r,p);h<Math.min(r,p);h++){if(!h){axisRejected++;continue;}
   for(let lam=-2*Math.max(t1,t2);lam<=2*Math.max(t1,t2);lam++){if(gcd(lam,T)!==1){axisRejected++;continue;}
    const L=lam*Q-eps*h*T;if(L>=0)continue;
    ok(!seen.has(L),"L-injection with true signed h, lambda");seen.add(L);Lcases++;
    ok(gcd(L,N)===1,"true full L unit");primeUnitL++;
   }
  }
 }
 const ks=[];
 for(let k=-6;k<=6;k++){if(k===0||gcd(k,R)!==1)continue;const z=inv(k,R);ok(!ks.some(a=>a.z===z),"short signed inverse collision");if(k<0)negativeK++;ks.push({k,z});kcases++;}
 for(const eps of [-1,1])for(const b0 of [-R-1,0,4,R+2]){
  const zks=ks.map(({k,z})=>({a:1+mod(k,7)/13,z}));
  let measured=0, expected=R*zks.reduce((a,x)=>a+x.a*x.a,0);
  for(let b=b0;b<b0+R;b++){let re=0,im=0;for(const {a,z} of zks){const t=2*Math.PI*mod(eps*z*b,R)/R;re+=a*Math.cos(t);im+=a*Math.sin(t);}measured+=re*re+im*im;}
  ok(Math.abs(measured-expected)<1e-7,"true pooled Parseval");parseval++;
 }
 for(const W of [R*P,2*R*P,R*R*P])for(const H of [1,r,p])for(const h of [1,Q,T]){
  const M=R*R*P/W, Xi2=3*W/(T*h),G=4;
  const lhs=(W/(R*Math.sqrt(P))*Math.sqrt(M*G)*Math.sqrt(H)/(Math.sqrt(Xi2)*G))**2;
  ok(Math.abs(lhs-T*h*H/(3*G))<1e-6,"physical scale cancellation");normEq++;
 }
}
// All logarithmic corners in units of 1/4,000,000.
let base=-Infinity,atAll=-Infinity,atH=-Infinity,atC=-Infinity,excAtAll=-Infinity,corners=0;
const theta=437500; // (7/64) 4e6
for(const s of [590580,590620])for(const g of [108800,160000])
for(const e of [-4000,4000])for(const w of [-4000,4000])for(const v of [0,1100]){
 const b=(7*s+e+v-4e6-g)/2;
 base=Math.max(base,b);
 const c=b+16000+14800, a=496000, rax=2*a+g+e-w-3*s;
 excAtAll=Math.max(excAtAll,rax);
 atAll=Math.max(atAll,c+theta-a+(7/64)*Math.max(0,rax));atH=Math.max(atH,c-48000);atC=Math.max(atC,c-48000);corners++;
}
ok(base===15320&&atAll===-12380&&atH===-1880&&atC===-1880&&excAtAll===-611740,"strict all exact scale corners");
console.log(JSON.stringify({Lcases,primeUnitL,axisRejected,kcases,parseval,normEq,negativeK,corners,base,atAll,atH,atC,excAtAll}));
