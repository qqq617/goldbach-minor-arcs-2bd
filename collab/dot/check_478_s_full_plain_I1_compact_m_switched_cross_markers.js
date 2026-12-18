// Exact arithmetic profile for the true auxiliary switched leaf.
const assert=(ok,s)=>{if(!ok)throw Error(s)};
const abs=x=>x<0n?-x:x;
const md=(a,m)=>((a%m)+m)%m;
const gc=(a,b)=>b===0n?abs(a):gc(b,a%b);
function iv(a,m){
 let x=md(a,m),y=m,s=1n,t=0n;
 while(y!==0n){const q=x/y;[x,y]=[y,x-q*y];[s,t]=[t,s-q*t];}
 assert(x===1n,"nonunit");return md(s,m);
}
const primes=[[13,17,19,23],[17,19,23,29],[19,23,13,17]].map(x=>x.map(BigInt));
const coats=[[1,1,1,1],[2,3,9,5],[4,5,25,7],[3,4,2,7],[3,7,14,83],[5,2,32,37],[7,11,11,31],[4,243,81,3]].map(x=>x.map(BigInt));
let cases=0,p2=0,t22=0,both=0,shared=0,jsA=0,right0=0,neg=0,pAxis=0,tAxis=0,kTwoAxis=0,pDnotJ=0;
const tags=Array(11).fill(0); let markedG=0;
for(const [r,p,t1,t2] of primes)for(const [a,d,d0,App] of coats){
 const Q=r*p,T=t1*t2,P=p*t2,R=r*t1,A=d*d0*App;
 assert(gc(A*a,Q*T)===1n&&gc(a,A)===1n,"invalid test leaf");
 for(const j of [1n,2n,5n,7n,37n,p,p*p,t2,t2*t2,p*p*t2*t2]) {
  if(gc(j,a*R)>1n)continue;
  const c=j*P;
  for(const eps of [1n,-1n])for(const k of [a,-a,2n*a,-2n*a]){
   if(abs(k)>=p || abs(k)>=r || abs(k)>=t1 || abs(k)>=t2 || gc(k,A)>1n)continue;
   const x0=md(eps*iv(k,P),P);
   for(const x of [1n,2n,3n,7n,11n,x0,md(x0+j,p*t2),md(c-1n,c)]){
    if(gc(x,c)>1n)continue;
    const b=md(App*iv(a*R*x,c),c);
    for(const lv of [-1n,0n,1n,2n])for(const l of [-17n,-1n,0n,1n,22n]){
     const la=x-eps*j*iv(k,P)+lv*c;
     const mu=r*b+j*t2*l;
     const u0=md(a*d*T*l*iv(d0,Q),Q);
     const u=u0>Q/2n?u0-Q:u0;
     
     const h=l<0n?-1n:1n;
     const m=eps*a*d*T*h*iv(d0,Q)+5000n*Q;
     assert((d0*m-eps*a*d*T*h)%Q===0n,"wrong m/h sign");
     assert((la-x+eps*j*iv(k,P))%c===0n,"wrong right sign");
     const shift=m-eps*a*d*T*h*iv(d0,Q);
     assert((l*shift)%Q===0n && (mu-r*b)*m-(r*c/Q)*l*eps*a*d*T*h*iv(d0,Q)===(r*c/Q)*l*shift,"wrong m phase");
     assert((d0*u-a*d*T*l)%Q===0n,"wrong h phase");
     assert(md(a*t1*mu*x-App,j*t2)===0n,"true jt2 gate");
     const D=a*t1*mu*la-App;
     assert(D!==0n && D%j===0n,"zero determinant or lost divisor");
     const e=D/j,L=la*k+eps*j,C=e*k+eps*a*t1*mu,U=d0*j*u-a*d*t1*mu,F=d0*u*L-d*C;
     assert(C%t2===0n&&U%r===0n,"t2 or r missing");
     assert(U*L+d*App*k===j*F&&(U*L+d*App*k)%p===0n,"p product mismatch");
     assert(C!==0n&&U!==0n&&F!==0n&&mu!==0n,"forbidden zero");
     if(la===0n){assert(j===1n,"lambda zero at j different from 1");++right0;}
     assert((U*L+d*App*k)%(j*p)===0n && F%p===0n,"lost jp lift at actual h phase");
     assert(md(k*x-L,c)===0n,"actual kx equals shifted L mod c");
     assert(j%p!==0n||D%p===0n,"p|j must imply p|D");
     assert((D%t2===0n)===(j%t2===0n),"true t2 D/j equivalence");
     if(D%p===0n) {
       if(j%p!==0n)++pDnotJ;
       assert(gc(d0*L,p)===1n&&md(u-d*C*iv(d0*L,p),p)===0n,"actual u endpoint");
       ++pAxis;
     } else if(j%t2===0n) {
       assert(gc(e,t2)===1n&&md(k+eps*a*t1*mu*iv(e,t2),t2)===0n,"true k AP");
       assert(k%a===0n&&abs(k)<t2,"k size and a gate");
       ++tAxis;
       if(j%(t2*t2)===0n)++kTwoAxis;
     }
     if(la===0n)assert(j%p!==0n&&j%t2!==0n,"zero axis overlaps");
     if (D%p!==0n && D%t2!==0n && la!==0n) {
       const records = [mu%r===0n,la%r===0n,D%r===0n,C%r===0n,
          mu%p===0n,la%p===0n,C%p===0n,la%t2===0n,U%t2===0n,u%t2===0n,u===0n];
       records.forEach((v,i)=>{if(v)++tags[i]});
       assert(records[6]===(u%p===0n),"true p-C/u equivalence");
       if(records.slice(0,4).some(Boolean))
        assert(gc(d0*j,r)===1n&&md(u-a*d*t1*mu*iv(d0*j,r),r)===0n,"r early u AP");
       if(records.slice(4,7).some(Boolean))
        assert(gc(d0*L,p)===1n&&md(u-d*C*iv(d0*L,p),p)===0n,"p early u AP");
       if(records.slice(7,10).some(Boolean))
        assert(gc(e,t2)===1n&&md(k+eps*a*t1*mu*iv(e,t2),t2)===0n,"t2 early k AP");
       const g=gc(D,k);
       assert(gc(D,a)===1n&&k%(a*g)===0n,"k endpoint progression");
       if(g>1n)++markedG;
     }
     if(j%(p*p)===0n)++p2;
     if(j%(t2*t2)===0n)++t22;
     if(j%(p*p*t2*t2)===0n)++both;
     if(gc(d,d0)>1n)++shared;
     if(gc(j,A)>1n)++jsA;
     if(eps<0n)++neg;
     ++cases;
    }
   }
  }
 }
}
assert(p2&&t22&&both&&shared&&jsA&&right0&&neg,"missing profile");

assert(pAxis>0&&pDnotJ>0&&tAxis>0&&kTwoAxis>0,"missing ordered axis");
assert(tags.every(n=>n>0)&&markedG>0,"missing true cross marker");
console.log({cases,tags,markedG});
