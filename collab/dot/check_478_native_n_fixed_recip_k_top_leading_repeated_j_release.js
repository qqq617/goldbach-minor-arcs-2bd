// Exact repeated p,t2 raw moduli: full-period alpha, integer h quotient and genuine lift profiles.
const assert=(p,m)=>{if(!p)throw Error(m);};
const mod=(x,m)=>(x%m+m)%m;
const gcd=(x,y)=>y?gcd(y,x%y):Math.abs(x);
function inv(a,m){if(m===1)return 0;let x=mod(a,m),v=m,s=1,t=0;while(v){let q=Math.floor(x/v);[x,v]=[v,x-q*v];[s,t]=[t,s-q*t];}assert(x===1,"nonunit");return mod(s,m);}
let rows=0,left=0,hPhase=0,negative=0,shared=0,repeatedP=0,repeatedT=0,both=0,
  pLift=0,tLift=0,tFree=0,pAP=0,tAP=0,yZero=0,ypZero=0,converse=0,hNonunit=0;
for(const [r,p,t1,t2] of [[3,5,7,11],[7,3,5,11],[11,5,7,3]]){
 const Q=r*p,T=t1*t2,R=r*t1,P=p*t2,N=Q*T;
 const A=17,a=19,delta=17;
 for(const i of [0,1,2])for(const t of [0,1,2])if(i||t)
 for(const cop of [1,13])
 for(const k of [-13,-1,1,13])if(gcd(k,N)===1)
 for(const eps of [-1,1])for(const x of [-7,-4,-2,-1,1,2,4,7]){
    const j=p**i*t2**t*cop,c=P*j,cp=c/p,Z=k*x+eps*j;
    if(gcd(x,j)!==1)continue;
    const f=gcd(j,k),k0=k/f,j0=j/f,iota=P*inv(P,Math.abs(k)),tau=(1-iota)/k;
    assert(Number.isInteger(tau),"signed k reciprocity quotient");
    for(const dL of [1,p,t2,P]){
     const L0=P/dL;
     for(let l=0;l<dL;l++){
       const z=mod(x+eps*j*tau+j*L0*l,c);
       if(gcd(z,c)!==1)continue;
       const alpha=dL*(k0*x+eps*j0);
       assert(mod(alpha-dL*(k0*z+eps*j0*iota),Math.abs(k0*c))===0,"actual complete signed left equation");
       assert(mod(z-x-eps*j*tau,c/dL)===0 && gcd(x,j)===1,"exact original residue lifting");++left;
       if(f>1)++shared;
       if(k<0)++negative;
       for(const dT of [1,t1,t2,T]){
         const g=gcd(dT,t2),omega0=mod(dT*A*inv(t1*z,cp),cp);
         for(const w of [omega0-cp,omega0,omega0+cp]){
           const Y=t1*w;
           assert(Y%dT===0,"integer right shortening");
           const y=Y/dT,D=(x*y-A)/j,yp=(Z*y-k*A)/j;
           assert(Number.isInteger(D)&&yp===eps*y+k*D&&mod(y*z-A,cp/g)===0,"exact divided shared t2 lock");
           assert(w*N*j===y*Q*dT*cp,"same real right Fourier phase");
           if(dT%t1!==0)assert(y%t1===0,"true t1 flag");
           const hquot=(r*A*dT*inv(R*z,c)-w)/cp;
           assert(Number.isInteger(hquot),"integer h quotient despite p nonunit");
           const u=mod(-a*T*inv(delta*dT,Q)*hquot,Q);
           const U=a*y-delta*j*u,V=a*yp-delta*Z*u;
           assert(U%r===0 && mod(V+k*L0*l*U,p)===0,"exact active r and p locks after j division");
           assert(U!==0,"r active nonzero");
           if(dL%p!==0)assert(V%p===0&&V!==0,"true p divisor if no p left lift");
           else {
             assert(U%p!==0,"actual unique p lift pivot"); let ct=0;
             for(let lP=0;lP<p;lP++)if(mod(V+k*L0*lP*U,p)===0)++ct;
             assert(ct===1,"p lift has one class");++pLift;
           }
           if(dT%t2!==0){
             assert(mod(yp+k*L0*l*y,t2)===0,"exact retained t2 lock after shared division");
             if(dL%t2===0){
               assert(y%t2!==0,"actual t2-unit slope");let ct=0;
               for(let q=0;q<t2;q++)if(mod(yp+k*L0*q*y,t2)===0)++ct;
               assert(ct===1,"one true t2 lift");++tLift;
             }
           }else if(dL%t2===0)++tFree;
           if(j%p===0 && dL%p!==0){
             assert(gcd(Z,p)===1,"marked p truth");for(const sh of [-1,0,1])assert((mod(V-delta*Z*sh,p)===0)===(sh%p===0),"actual marked u class");
             ++pAP;
           }
           if(j%t2===0&&dL%t2!==0&&dT%t2!==0){
             assert(gcd(Z,t2)===1,"marked t2 truth");for(const sh of [-1,0,1])assert((mod(yp+Z*sh,t2)===0)===(sh%t2===0),"actual marked Y class");
             ++tAP;
           }
           for(const h of [-1,1]){
             const mh=mod(eps*a*T*h*inv(delta*dT,Q),Q);
             assert(mod(mh*(r*A*dT*inv(R*z,c)-w)-mh*hquot*cp,Q*cp)===0,"exact integer h shift");
             assert(mod(mh*hquot+eps*h*u,Q)===0,"actual h sign");
             ++hPhase;
           }
           for(const sh of [-1,0,1]){
             const u2=u+sh, U2=a*y-delta*j*u2,V2=a*yp-delta*Z*u2;
             const mark=U2%r===0 && mod(V2+k*L0*l*U2,p)===0;
             assert(mark===(mod(u2-u,Q)===0),"h lock converse without inverse c' mod p");
             ++converse;
           }
           if(i>=2)++repeatedP;if(t>=2)++repeatedT;if(i&&t)++both;if(gcd(Q,cp)>1)++hNonunit;
           if(y===0){assert(A%j===0,"literal Y zero");++yZero;}
           if(yp===0){assert(Z!==0&&k*A%Z===0,"literal Yprime zero");++ypZero;}
           ++rows;
         }
       }
     }
    }
 }
}
assert(rows&&left&&hPhase&&negative&&shared&&repeatedP&&repeatedT&&both&&pLift&&tLift&&tFree&&pAP&&tAP&&hNonunit,"actual repeated/lift cases");
const generic=3000+9200+9100-580000,zero=generic+21320;
assert(generic===-558700&&zero===-537380,"exact physical corner");
console.log({rows,left,hPhase,negative,shared,repeatedP,repeatedT,both,pLift,tLift,tFree,pAP,tAP,yZero,ypZero,converse,hNonunit,generic,zero});