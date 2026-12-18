
'use strict';
const assert = (v,tag) => { if(!v) throw new Error(tag); };
const mod=(a,m)=>((a%m)+m)%m;
const gcd=(a,b)=>{while(b){[a,b]=[b,a%b];}return Math.abs(a);};
function inv(a,m){let x=1,y=0,b=m;a=mod(a,m);while(b){const d=(a-a%b)/b;[a,b]=[b,a-d*b];[x,y]=[y,x-d*y];}assert(a===1,'nonunit '+m);return mod(x,m);}
const ctr=(a,q)=>mod(a,q)===0;
let charts=0, rows=0, folds=0, centerCases=0, frequencies=0, shear=0;
const shared={r:0,p:0,t1:0,t2:0,ramified:0};
const orders=[[3,5,7,11],[5,7,3,11],[5,3,11,7],[7,11,3,5]];
for(const [r,p,t1,t2] of orders){
 const Q=r*p,T=t1*t2,N=Q*T,R=r*t1,P=p*t2,I=P*inv(P,R);
 const Ls=new Set([1,2,r,p,t1,t2,r*r,p*p,t1*t1,t2*t2,r*p,t1*t2,r*p*t2]);
 for(const L of Ls)for(const eps of [-1,1])for(const k of [-2,1])for(const A of [13,17]){
  const c=N*L;
  const xs=[];
  for(let x=-4*L-9;x<=4*L+9;x++){
   const y=x-eps*k*L;
   if(x && y && gcd(x,L*r*t1)===1 && gcd(y,p*t2)===1)xs.push(x);
  }
  for(const x of [...xs.slice(0,2),...xs.slice(-2)]){
   if(xs.length<4)continue;
   const y=x-eps*k*L,X=mod(y+eps*k*L*I,c);
   assert(gcd(X,c)===1,'X unit'); const invX=inv(X,c);
   const nt=mod(A*inv(x,L),L);
   charts++;
   for(const [name,q] of [['r',r],['p',p],['t1',t1],['t2',t2]]){
    if(ctr(L,q))shared[name]++;
   }
   if([r,p,t1,t2].some(q=>ctr(L,q*q)))shared.ramified++;
   for(const j of [-7,-3,-1,0,2,5,8]){
    const n=nt+L*j,E=(x*n-A)/L,F=(y*n-A)/L;
    assert(Number.isInteger(E)&&Number.isInteger(F),'integral carriers');
    for(let u=0;u<Q;u++){
     const z=mod(u*inv(T,Q),Q), red=(ctr(E-u*x,r)&&ctr(F-u*y,p));
     let mass=0;
     for(const [b,mu] of [[1,1],[t1,-1],[t2,-1],[T,1]]){
      let local=0;
      for(let l=0;l<b;l++){
       const no=n-c*l/b;
       const raw=ctr(no-A*invX-T*L*z,c);
       const divided=red && ctr(E-x*N*l/b,t1) && ctr(F-y*N*l/b,t2);
       assert(raw===divided,'original lock vs divided');
       local+=Number(raw);folds++;
      }
      const required=red&&(ctr(b,t1)||ctr(E,t1))&&(ctr(b,t2)||ctr(F,t2));
      assert(local===Number(required),'unique finite class (or no class)');
      mass+=mu*(T/b)*local;
     }
     assert(mass===Number(red)*(t1*Number(ctr(E,t1))-1)*(t2*Number(ctr(F,t2))-1),'neutral centered mass');
     const ec=E-u*x, fc=F-u*y;
     assert(E*fc-F*ec===-eps*k*A*u,'four entries determinant');
     shear++;
    }
    const ur=mod(E*inv(x,r),r),up=mod(F*inv(y,p),p);
    for(const h of [-2,-1,1,2]){
     assert(Math.abs(h)<Math.min(r,p) && gcd(h,Q)===1,'actual signed h unit');
     for(const [kept,qmiss] of [[0,p],[0,r],[r,p],[p,r]]){
      const viewed=new Map();
      for(let u=0;u<Q;u++){
       if(kept===r && mod(u,r)!==ur)continue;
       if(kept===p && mod(u,p)!==up)continue;
       const e=mod(-eps*h*u,Q), other=Q/qmiss,w=mod(e,other);
       if(!viewed.has(w))viewed.set(w,new Set());
       assert(!viewed.get(w).has(mod(e,qmiss)),'unique Fourier exponent');
       viewed.get(w).add(mod(e,qmiss));
      }
      for(const v of viewed.values())assert(v.size===qmiss,'complete vanishing prime root orbit');
      frequencies++;
     }
     const u0=mod(ur*p*inv(p,r)+up*r*inv(r,p),Q);
     assert(ctr(E-u0*x,r)&&ctr(F-u0*y,p),'unique active u');
     centerCases++;
    }
    rows++;
   }
  }
 }
}
console.log({charts,rows,folds,centerCases,frequencies,shear,shared});
