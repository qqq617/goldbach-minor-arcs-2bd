"use strict";
const ok=(x,m)=>{if(!x)throw Error(m)},md=(n,q)=>(n%q+q)%q;
function g(a,b){a=Math.abs(a);b=Math.abs(b);while(b)[a,b]=[b,a%b];return a;}
function iv(a,q){if(q===1)return 0;let s=1,t=0,x=md(a,q),y=q;while(y){let k=Math.floor(x/y);[x,y]=[y,x-k*y];[s,t]=[t,s-k*t];}ok(x===1,"inverse");return md(s,q);}
const H=(n,q)=>+(md(n,q)===0), U=(n,q)=>+(g(n,q)===1);
const cis=(a,q)=>{const x=2*Math.PI*md(a,q)/q;return [Math.cos(x),Math.sin(x)]},P=(a,b)=>[a[0]+b[0],a[1]+b[1]],S=(x,a)=>[x*a[0],x*a[1]],M=(a,b)=>[a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]];
const EQ=(a,b,m)=>ok(Math.hypot(a[0]-b[0],a[1]-b[1])<1e-8,m);
let raw=0,def=0,shared=0,zeroXi=0,rot=0,single=0,double=0,J0=0,A0=0,one=0,nb=0;
for(const [r,p,t1,t2] of [[3,5,7,11],[5,7,3,11],[7,3,11,5]])for(const eps of [-1,1])for(const k of [-2,1,4]){
 const Q=r*p,N=Q*t1*t2,A=13;
 for(const C of [2,4,17,19,r,r*r,p,p*p,t1,t2,t1*t2,A,2*A]){
  const cop=U(C,A*N);
  for(let xi=-15;xi<=15;xi++)for(let n=-20;n<=20;n++){
   const B=n*xi-A,n1=n+eps*k*C;
   if(C===1||B%C||!U(n,C))continue;
   ok(n&&n1,"both n carriers nonzero even on passives");
   const D=B/C,D1=D+eps*k*xi;
   const Tp=H(n,t2)-1/t2,Tr=H(n1,t1)-1/t1,Ep=H(D,t2)/t2,Er=H(D1,t1)/t1;
   if(B===0)A0++;if(D1===0)nb++;
   for(let u=1;u<Q;u++)if(U(u,Q)){
    const F=D*u+n,F1=D1*u+n1,J=C+u*xi;
    ok(xi*F-J*D===A&&xi*F1-J*D1===A,"two true affine identities");
    if(H(F,p)&&H(F1,r)){
     ok(n&&n1&&D&&D1&&F&&F1&&U(J,Q),"active carriers are nonzero and J unit");
     ok(Math.abs((Tp+Ep)*(Tr+Er)-Tp*Tr-Tp*Er-Ep*Tr-Ep*Er)<1e-9,"defect expansion");
     raw++;if(Ep+Er>0)def++;if(g(C,N)>1)shared++;if(xi===0)zeroXi++;
    }
    if(cop){
     if(U(J,Q)){
      const a=md(u*A*iv(J,Q),Q);
      ok(H(F,p)===H(n-a,p)&&H(F1,r)===H(n1-a,r),"true n roots");
      const L=(H(n-a,p)-1/p)*(H(n1-a,r)-1/r);
      ok(Math.abs(H(F,p)*H(F1,r)-L-H(F,p)/r-H(F1,r)/p+1/Q)<1e-9,"exact n-center change");
     }else ok(!(H(F,p)&&H(F1,r)),"invalid J forbids full root");
     if(H(J,p)&&H(F1,r)){
      ok(J!==0&&F1!==0,"hole prime and opposing active carrier");single++;
     }
     if(H(J,r)&&H(F,p)){
      ok(J!==0&&F!==0,"reversed hole prime and opposing active carrier");single++;
     }
     if(J===0){ok(Math.abs(xi)===1&&Math.abs(u)===C,"both-hole integer zero");J0++;}
     rot++;
    }
   }
   if(!cop)continue;
   // Exact complete killed-slot finite identity with primitive h and full u.
   for(const h of [-2,-1,1,2])if(U(h,Q)){
    const pair=[[r,p,D1,n1],[p,r,D,n]];
    for(const [q,l,Bq,nq] of pair){
     const hole=U(xi,q)?cis(eps*h*C*iv(l*xi,q),q):[0,0];
     const I=U(Bq*nq,q);
     const a=I?cis(eps*h*nq*iv(l*Bq,q),q):[0,0];
     let S1=[0,0],S2=[0,0];
     for(let v=1;v<q;v++){
      const X=cis(-eps*h*v*iv(l,q),q);
      if(U(C+v*xi,q))S1=P(S1,X);
      if(H(Bq*v+nq,q))S2=P(S2,X);
     }
     EQ(S1,P([-1,0],S(-1,hole)),"unit mean minus actual exceptional root");
     EQ(S2,a,"opposing root exact");
     if(U(xi,q))one++;
    }
    let S0=[0,0];
    for(let u=1;u<Q;u++)if(U(u,Q)&&U(C+u*xi,Q))S0=P(S0,cis(-eps*h*u,Q));
    const loc=(q,l)=>P([-1,0],U(xi,q)?S(-1,cis(eps*h*C*iv(l*xi,q),q)):[0,0]);
    EQ(S0,M(loc(r,p),loc(p,r)),"double missing exact CRT");
    double++;
   }
  }
 }
}
const phy=3625,two=13000,u=1000,harm=10000,slack=10000,Smin=1476450;
ok(phy+two+u+harm+slack-Smin===-1438825,"strict primary exponent");
ok(raw&&shared&&def&&zeroXi&&rot&&single&&double&&J0&&A0&&one&&nb,"all edge classes alive");
console.log(JSON.stringify({raw,def,shared,zeroXi,rot,single,double,J0,A0,one,nb,exponentNumerator:-1438825,denominator:10000000}));