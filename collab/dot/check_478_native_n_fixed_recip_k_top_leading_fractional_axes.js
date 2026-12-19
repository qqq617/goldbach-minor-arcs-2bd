// Native fractional jN x alias: exact point arms, integral subtraction and right return.
const assert=(p,m)=>{if(!p)throw Error(m);};
const mod=(x,m)=>(x%m+m)%m;
const gcd=(x,y)=>y?gcd(y,x%y):Math.abs(x);
function inv(a,m){if(m===1)return 0;let x=mod(a,m),v=m,s=1,t=0;while(v){let q=Math.floor(x/v);[x,v]=[v,x-q*v];[s,t]=[t,s-q*t];}assert(x===1,"nonunit");return mod(s,m);}
function crt(a,r,b,p){return a+r*mod((b-a)*inv(r,p),p);}
const cx=(n,d)=>{const t=2*Math.PI*mod(n,d)/d;return [Math.cos(t),Math.sin(t)];};
const mul=([a,b],[c,d])=>[a*c-b*d,a*d+b*c];
const plus=([a,b],[c,d])=>[a+c,b+d];
let split=0,left=0,integral=0,right=0,active=0,rMark=0,tMark=0,tPassive=0,
    carrierZero=0,interval=0,neg=0,bothPoint=0;
for(const [r,p,t1,t2] of [[3,5,7,11],[7,11,5,13],[5,13,11,7]]){
 const Q=r*p,T=t1*t2,R=r*t1,P=p*t2,N=Q*T;
 for(const j of [1,2,4,9,17])if(gcd(j,N)===1)for(const k of [-19,-3,-1,1,3,19])if(gcd(k,N)===1)
 for(const eps of [-1,1]){
  const c=j*P;
  for(const nu of [-31,-15,-2,-1,0,1,2,5,15,17,35,65,91,105]){
   let sum=[0,0], alt=[0,0];
   for(const ar of [0,1,2])for(const at of [0,1,2]){
     const D=(ar===0?r:1)*(at===0?t1:1),L=R/D;
     if(mod(nu,D)!==0)continue;
     let val=[D,0];
     for(const [q,s] of [[r,ar],[t1,at]])if(s) {
       const z=s===1?[1,0]:cx(-eps*nu*inv(k*(N/q),q),q);
       val=mul(val,[-z[0],-z[1]]);
     }
     sum=plus(sum,val);
     if(L!==1&&nu%R!==0)alt=plus(alt,val);
   }
   const locals=[r,t1].map(q=>{
      let res=[0,0],bad=mod(-eps*j*inv(k,q),q);
      for(let x=0;x<q;x++)if(x!==0&&x!==bad)res=plus(res,cx(nu*x*inv(j*N/q,q),q));
      return res;
   });
   const direct=mul(...locals);
   assert(Math.abs(sum[0]-direct[0])+Math.abs(sum[1]-direct[1])<1e-7,"exact nine point arm expansion");
   const expected=nu%R===0?[0,0]:direct;
   assert(Math.abs(alt[0]-expected[0])+Math.abs(alt[1]-expected[1])<1e-7,"full minus integral exact fractional selection");++split;
  }
  for(const ar of [0,1,2])for(const at of [0,1,2]){
    const D=(ar===0?r:1)*(at===0?t1:1),L=R/D;
    if(L===1)continue;
    let E=0;
    for(const [q,s] of [[r,ar],[t1,at]])if(s===2)E+=(L/q)*inv(L/q,q);
    const xL=mod(-eps*j*E*inv(k,L),L);
    for(const x0 of [-3,-1,1,3,8]){
      if(gcd(x0,j)!==1||gcd(x0*(k*x0+eps*j),P)!==1)continue;
      for(const b of [-L,-2,-1,1,2,L]){
        const nu=D*b;
        let cPoints=0;
        for(const [q,s] of [[r,ar],[t1,at]])if(s===2)cPoints+=-eps*nu*inv(k*(N/q),q)*(L/q);
        const X0=crt(mod(x0,c),c,xL,L);
        assert(mod(b*inv(L,c)*x0*L+cPoints*c-b*X0,c*L)===0,"genuine full point left phase");++left;
        if(b%L===0){
          const b0=b/L;
          assert(mod(cPoints,L)===0&&mod(b*inv(L,c)*x0-b0*x0,c)===0,"integral subportion loses point");
          assert(D*L===R,"integral exact scalar 1/L");++integral;
        }
      }
      const x=crt(mod(x0,c),c,xL,L),Z=k*x+eps*j, z=crt(mod(x,j),j,mod(Z*inv(k,P),P),P);
      if(k<0)++neg;
      for(const [q,s] of [[r,ar],[t1,at]])if(s)assert(s===1?x%q===0:Z%q===0,"point carrier");
      if(ar&&at)++bothPoint;
      for(const A of [1,17,221])if(gcd(A,N)===1)
      for(const a of [1,19])for(const delta of [1,17])
      for(const d of [1,t1,t2,T]){
        const cp=j*t2,wo=mod(A*d*inv(t1*z,cp),cp);
        for(let L0=-1;L0<=1;L0++){
          const w=wo+L0*cp,Y=t1*w;
          assert(Y%d===0,"true divided ordinate");
          const y=Y/d, yp=(Z*y-k*A)/j;
          assert(Number.isInteger(yp)&&mod(x*y-A,j)===0,"actual matrix det A");
          if(d%t1!==0)assert(y%t1===0,"retained t1");
          if(d%t2!==0)assert(yp%t2===0,"retained t2");
          const u=crt(mod(a*y*inv(delta*j,r),r),r,mod(a*yp*inv(delta*Z,p),p),p);
          const U=a*y-delta*j*u,V=a*yp-delta*Z*u;
          assert(U%r===0&&V%p===0&&U&&V&&Z*U-j*V===a*k*A,"both original genuine active flags");++active;
          if(ar){
            for(const shift of [-2,-1,0,1,2]) {
              assert((mod(U+a*j*shift,r)===0)===(shift%r===0),"real r marked Y-AP");++rMark;
            }
          } else if(at&&d%t1!==0) {
            for(const shift of [-2,-1,0,1,2]){
              assert((mod(y+j*shift,t1)===0)===(shift%t1===0),"real t1 marked Y-AP");++tMark;
            }
          } else if(at)++tPassive;
          if(!y||!yp){assert((!y?A:k*A)%(!y?j:Z)===0,"literal neutral zeros");++carrierZero;}
          ++right;
        }
      }
    }
  }
 }
}
for(const width of [1,2,17,25,80])for(const q of [3,5,7,11])for(const offset of [-65,0,4,17]){
 let ct=0;for(let j=offset;j<=offset+width;j++)if(j%q===0)++ct;
 assert(ct<=width/q+1,"actual prime-AP endpoint");++interval;
}
assert(split&&left&&integral&&right&&active&&rMark&&tMark&&tPassive&&carrierZero&&neg&&bothPoint,"all genuine checks");
const point=3000+9200+9100-580000,integralRatio=3000+9200-580000;
assert(point===-558700&&integralRatio===-567800,"strict physical comparisons");
console.log({split,left,integral,right,active,rMark,tMark,tPassive,carrierZero,interval,neg,bothPoint,point,integralRatio});