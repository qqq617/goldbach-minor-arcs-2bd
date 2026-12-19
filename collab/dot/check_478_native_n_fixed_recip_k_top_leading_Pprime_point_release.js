// Exact native P' root-point release, with two independent IE profiles.
const aok=(p,m)=>{if(!p)throw Error(m);};
const mod=(x,m)=>(x%m+m)%m;
const gcd=(x,y)=>y?gcd(y,x%y):Math.abs(x);
function inv(a,m){if(m===1)return 0;let x=mod(a,m),v=m,s=1,t=0;while(v){let q=Math.floor(x/v);[x,v]=[v,x-q*v];[s,t]=[t,s-q*t];}aok(x===1,"nonunit");return mod(s,m);}
function crt(a,r,b,p){return a+r*mod((b-a)*inv(r,p),p);}
let left=0,right=0,both=0,pFree=0,tUnique=0,tFree=0,dLK=0,dTK=0,phaseH=0,pPhases=0,tPhases=0,
    yZero=0,ypZero=0,tZero=0,pAP=0,tAP=0,missing=0,neg=0,fullUnitX0=0;
for(const [r,p,t1,t2] of [[3,5,7,11],[7,11,5,13]]){
 const Q=r*p,T=t1*t2,R=r*t1,P=p*t2,N=Q*T;
 const a=17,delta=19;
 for(const j of [1,2,4,17])if(gcd(j,N)===1)
 for(const k of [-17,-1,1,17])if(gcd(k,N)===1)
 for(const eps of [-1,1])
 for(const s of [p,t2,P])for(const dL of [1,p,t2,P]){
   const B=P/s,c1=j*B,g=gcd(dL,B),dS=gcd(dL,s);
   for(const x0 of [-7,-1,0,1,9]){
     const Z0=k*x0+eps*j;
     if(gcd(x0,j)!==1||gcd(Z0,B)!==1)continue;
     if(B>1&&x0%B===0)++fullUnitX0;
     const xibase=mod(dL*inv(s,c1)*x0,c1);
     const zp=s%p===0?mod(eps*j*inv(k,p),p):mod(Z0*inv(k,p),p);
     const zt=s%t2===0?mod(eps*j*inv(k,t2),t2):mod(Z0*inv(k,t2),t2);
     for(const xi of [xibase-c1,xibase,xibase+c1]){
       const x=s*xi/dL,Z=k*x+eps*j;
       aok(xi%g===0&&Number.isInteger(x)&&gcd(x,j)===1&&mod(x-x0,c1/g)===0&&x%(s/dS)===0,"exact true left division and point residue");
       aok(mod(s*xi-dL*x0,c1)===0,"left converse");++left;
       if(dL>1)++dLK;
       if(k<0)++neg;
       for(const A of [1,17,221])if(gcd(A,N)===1)
       for(const dT of [1,t1,t2,T]){
         const cr=j*t2,wo=crt(mod(dT*A*inv(t1*x,j),j),j,s%t2===0?mod(eps*k*A*dT*inv(j*t1,t2),t2):mod(dT*A*inv(t1*zt,t2),t2),t2);
         for(const w of [wo-cr,wo,wo+cr]){
           const Y=t1*w,y=Y/dT,yp=(Z*y-k*A)/j;
           aok(Number.isInteger(y)&&mod(x*y-A,j)===0&&Number.isInteger(yp),"true right whole class");
           aok(w*N*j===y*Q*dT*cr,"exact right hat");
           if(dT>1)++dTK;
           if(dT%t1!==0)aok(y%t1===0,"actual t1");
           if(dT%t2!==0){
             if(s%t2===0)aok(mod(j*y-eps*k*A,t2)===0,"t2 point flag");
             else if(g%t2===0){aok(y%t2!==0&&mod(y*zt-A,t2)===0,"unique free t2 root");++tUnique;}
             else aok(yp%t2===0,"known t2 flag");
           }else if(s%t2!==0&&g%t2===0){
             aok(w%t2===0,"multiple t2 root"); for(let z=1;z<t2;z++)aok(mod(w-dT*A*inv(t1*z,t2),t2)===0,"all free t2 roots true");
             ++tFree;
           }
           for(const h of [-1,1]){
             const mh=mod(eps*a*T*h*inv(delta*dT,Q),Q),lam=dT*(mh+Q);
             aok(mod(mh*w*inv(Q,cr)*Q-mh*w+eps*a*h*y*inv(delta*j,Q)*cr,Q*cr)===0,"original right reciprocity");++phaseH;
             const tstep=s%t2===0?eps*k*A*dT*inv(j*j*t1,t2):dT*A*inv(j*t1*zt,t2);
             aok(mod(w*inv(j,t2)-tstep,t2)===0,"correct t2 point/ordinary right coefficient");
             if(s%t2===0)aok(mod(A*lam*inv(R*(j*p)*zt,t2)-eps*k*A*lam*inv(j*j*Q*t1,t2),t2)===0,"exact t2 omitted point");++tPhases;
             const pp=s%p===0?a*k*A*h*inv(delta*r*j*j,p):eps*a*A*h*inv(delta*j*r*zp,p);
             aok(mod(A*lam*inv(j*r*T*zp,p)-pp,p)===0,"actual p-root or point h phase");++pPhases;
             const ur=mod(a*y*inv(delta*j,r),r);
             const up=s%p===0?mod(a*y*inv(delta*j,p)-eps*a*k*A*inv(delta*j*j,p),p):
                    mod(a*y*inv(delta*j,p)-a*A*inv(delta*j*zp,p),p);
             const u=crt(ur,r,up,p),W=a*y-delta*j*u;
             aok(mod(-eps*a*h*y*inv(delta*j,Q)+r*pp+eps*h*u,Q)===0,"right plus p correct h phase");
             aok(W%r===0&&W!==0,"true nonzero r carrier");
             if(s%p===0)aok(mod(j*W-eps*a*k*A,p)===0&&j*W!==eps*a*k*A,"p point true nonzero");
             else if(g%p===0){aok(gcd(W,p)===1&&mod(W*zp-a*A,p)===0,"unique free p root");++pFree;}
             else aok(mod(a*yp-delta*Z*u,p)===0&&a*yp!==delta*Z*u,"p known nonzero");
             const s0=s%p===0?p:t2;
             if(dL%s0!==0){
               aok(x%s0===0,"actual selected point prime divides x");
               if(s0===p){
                 for(const b of [-1,0,1])aok((mod(j*(W-delta*j*b)-eps*a*k*A,p)===0)===(b%p===0),"true p u AP");
                 ++pAP;
               } else if(dT%t2!==0){
                 for(const b of [-1,0,1])aok((mod(j*(y+j*b)-eps*k*A,t2)===0)===(b%t2===0),"true t2 y AP");
                 ++tAP;
               } else ++missing;
             }
           }
           if(!y){aok(A%j===0,"y zero j divisor");++yZero;}
           if(!yp){aok(Z!==0&&(k*A)%Z===0,"yprime zero actual Z divisor");++ypZero;}
           if(s%t2===0&&j*y===eps*k*A){aok(k*A%j===0,"t2 point carrier zero");++tZero;}
           if(s===P)++both;++right;
         }
       }
     }
   }
 }
}
aok(left&&right&&both&&pFree&&tUnique&&tFree&&dLK&&dTK&&phaseH&&pPhases&&tPhases&&yZero&&ypZero&&tZero&&pAP&&tAP&&missing&&neg&&fullUnitX0,"all true free/zero branches");
const point=3000+9200+9100-580000,zero=point+21320;
aok(point===-558700&&zero===-537380,"fixed exponents");
console.log({left,right,both,pFree,tUnique,tFree,dLK,dTK,phaseH,pPhases,tPhases,yZero,ypZero,tZero,pAP,tAP,missing,neg,fullUnitX0,point,zero});