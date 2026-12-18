
'use strict';
function ck(t,s){if(!t)throw Error(s);}
const mod=(a,m)=>((a%m)+m)%m;
const gcd=(a,b)=>{while(b){[a,b]=[b,a%b];}return Math.abs(a);};
const div=(q,n)=>mod(n,q)===0;
function inv(a,m){let x=1,y=0,b=m;a=mod(a,m);while(b){const d=(a-a%b)/b;[a,b]=[b,a-d*b];[x,y]=[y,x-d*y];}ck(a===1,'nonunit');return mod(x,m);}
let nforward=0,nreverse=0,nshared=0,bad=0,wouldFail=0,zp=0,zr=0,zxi=0,al=0,nnonunitA=0;
for(const [r,p,t1,t2] of [[3,5,7,11],[5,7,3,11],[7,11,3,5]]){
 const Q=r*p,T=t1*t2,N=Q*T,R=r*t1,P=p*t2, iota=p*inv(p,R);
 for(const [s,d] of [[1,1],[2,-1],[-2,3],[7,2],[-13,-5]]){
  if(gcd(s,Q)!==1)continue;
  const da=inv(T*s,Q)+Q*d,bA=(T*s*da-1)/Q;
  ck(T*s*da-Q*bA===1,'normalized AL determinant');
  ck(div(Q,T*s*da-1),'signed AL d');al++;
 }
 const Cs=new Set([1,2,4,r,p,r*r,p*p,r*p,2*r,2*p]);
 for(const C of Cs)if(gcd(C,T)===1){
  const c=Q*C,ell=t1*c;
  for(const A of [2,4,13,17,19])if(gcd(A,N)===1)
  for(const k of [-2,-1,1,2])for(const eps of [-1,1]){
   for(let w=1;w<c;w++)if(gcd(w,c)===1)
   for(const u of [-Q-2,-1,1,2,Q+4]){
    if(gcd(u,Q)!==1)continue;
    const b0=mod(t1*w-eps*k*p*C*inv(P,R),ell);
    const z0=mod(A*inv(T*w,c)-C*inv(u,Q),c);
    for(const [bJ,zJ] of [[0,0],[-1,0],[0,-1],[-1,-1],[1,-1]]){
     const b=b0+ell*bJ,xi=z0+c*zJ,n=t2*b;
     const Rot=n+eps*k*C*iota;
     ck(div(ell,Rot-T*w),'rotated idempotent lock');
     ck(div(C,n*xi-A),'divided determinant');
     const D=(n*xi-A)/C,D1=D+eps*k*xi,J=u*xi+C,g=u*D+n,g1=g+eps*k*J;
     ck(!div(p,b)&&b!==0,'true p-unit b');
     ck(gcd(J,Q)===1&&J!==0,'J unit');
     ck(n+eps*k*C!==0&&div(t1,n+eps*k*C),'neutral t1');
     ck(div(p,g)&&div(r,g1),'two moving carriers');
     ck(xi*g-J*D===A&&xi*g1-J*D1===A,'rotated two determinants');
     ck(n*xi-A!==0&&D!==0,'nonzero C divisor');
     if(g===0){ck(D*J===-A&&g1!==0,'p zero');zp++;}
     if(g1===0){ck(D1*J===-A&&g!==0,'r zero');zr++;}
     if(xi===0){ck(div(C,A),'xi zero');zxi++;}
     ck(gcd(n,C)===1,'unit at C');
     if(gcd(C,Q)>1)nshared++;
     if(gcd(C,A)>1)nnonunitA++;
     const w2=mod((Rot/t1)*inv(t2,c),c);
     ck(w2===w,'unique lift w');nforward++;
     if(!div(ell,n+eps*k*C-T*w))wouldFail++;
    }
   }
   // Sample reverse tests independently, including false weak-root rows.
   for(let ij=0;ij<Math.min(c*ell,600);ij++){
    const b=mod(17*ij+7,ell)-Math.floor(ell/2), xi=mod(11*ij+3,c)-Math.floor(c/2), u=(ij%2)?-1:1;
    const n=t2*b, Rot=n+eps*k*C*iota, cond=div(t1,n+eps*k*C)&&div(C,n*xi-A);
    let weak=false;
    if(cond){
     const D0=(n*xi-A)/C;
     weak=div(p,u*D0+n)&&div(r,u*(D0+eps*k*xi)+n+eps*k*C);
    }
    let exact=false;
    if(div(t1,Rot)){
     const w=mod((Rot/t1)*inv(t2,c),c);
     if(gcd(w,c)===1)exact=div(c,xi+C*inv(u,Q)-A*inv(T*w,c))&&div(ell,b-t1*w+eps*k*p*C*inv(P,R));
    }
    ck(exact===(weak&&gcd(n,C)===1),'if and only if, includes n nonunits');
    if(weak&&!exact)bad++;
    nreverse++;
   }
  }
 }
}
ck(zp===0&&zr===0&&zxi>0&&bad>0&&nshared>0&&nnonunitA>0&&wouldFail>0,'exact nonvacuity and nonzero checks');
console.log({nforward,nreverse,nshared,bad,wouldFail,zp,zr,zxi,al,nnonunitA});
