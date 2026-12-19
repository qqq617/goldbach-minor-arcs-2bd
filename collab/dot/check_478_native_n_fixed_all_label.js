(()=> {
 const mod=(a,n)=>((a%n)+n)%n,g=(a,b)=>b?g(b,a%b):Math.abs(a);
 const inv=(a,n)=>{if(n===1)return 0;let x=1,y=0,b=n;a=mod(a,n);while(b){let k=Math.floor(a/b);[a,b]=[b,a-k*b];[x,y]=[y,x-k*y];}if(a!==1)throw Error("inv");return mod(x,n);};
 const check=(a,b)=>{if(!a)throw Error(b);};
 const crt=(a,m,b,n)=>a+m*mod((b-a)*inv(m,n),n);
 let rows=0, repeat=0, sharedNk=0,sharedNu=0,sharedA=0,signed=0,freqs=0, nUnitLoss=0;
 for(const tuple of [[3,5,7,11],[5,7,11,3],[7,3,5,11]]){
   const [r,p,t1,t2]=tuple,Q=r*p,T=t1*t2,N=Q*T,R=r*t1,P=p*t1;
   for(const x of [-18,-16,-13,-8,-5,-4,-3,-2,-1,1,2,3,4,5,8,13,16,18]){
    const n=t2*x,s=Math.sign(n),c=r*Math.abs(n);
    if(g(c,P)!==1)continue;
    for(const A of [16,26,38,64,104]){
     if(g(A,N)!==1)continue;
     for(const k of [-13,-8,-4,-2,-1,1,2,4,8,13])for(const u of [-13,-8,-4,-2,-1,1,2,4,8,13])for(const eps of [-1,1]){
      if(g(k,N)!==1||g(u,Q)!==1)continue;
      const tau=n*inv(eps*k,r);
      for(let X=1;X<c;X+=17){
       if(g(X,c)!==1)continue;
       const C=crt(X-tau,c,-eps*n*inv(k,t1),t1)+c*t1;
       const D=crt(-A*inv(X,c)-n*inv(u,r),c,-n*inv(u,p),p)-c*p;
       const xi=(A+C*D)/n,n1=n+eps*k*C,D1=D+eps*k*xi;
       check(g(n,C)===1&&Number.isInteger(xi),"primitive det");
       check(mod(n1,t1)===0&&mod(n+u*D,p)===0&&mod(n1+u*D1,r)===0,"active flags");
       check(mod(C+tau,c)===X&&mod(D+A*inv(C+tau,c)+n*inv(u,r),c)===0,"converse");
       rows++;repeat+=+(g(n,r)>1);sharedNk+=+(g(n,k)>1);sharedNu+=+(g(n,u)>1);sharedA+=+(g(n,A)>1);signed+=+(n<0);nUnitLoss+=+(g(n,u*k)>1);
       for(const [beta,v] of [[-5,1],[2,11]]){
        const gamma=s*v,Xres=mod(X*inv(t1,c),c);
        const cPhase=beta*inv(t1,c)*C+gamma*inv(p,c)*D;
        const core=beta*Xres-gamma*A*inv(P*Xres,c);
        const tPart=beta*inv(c,t1)*C, pPart=gamma*inv(c,p)*D;
        const lcm=c*p*t1;
        const lhs=cPhase*p*t1+tPart*c*p+pPart*c*t1;
        const rhs=core*p*t1+(-s*eps*beta*inv(k,R))*(lcm/R)+(-v*inv(u,Q))*(lcm/Q);
        check(mod(lhs-rhs,lcm)===0,"full signed Poisson atom");
        freqs++;
       }
      }
     }
    }
   }
 }
 check(rows&&repeat&&sharedNk&&sharedNu&&sharedA&&signed&&nUnitLoss,"non-vacuity");
 const result={rows,repeat,sharedNk,sharedNu,sharedA,signed,freqs,nUnitLoss};
 if(typeof text==="function")text(result);else console.log(result);
})();