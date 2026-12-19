"use strict";
const abs=Math.abs;
const assert=(b,s)=>{if(!b)throw Error(s||"assertion");};
const mod=(a,m)=>{m=abs(m);return ((a%m)+m)%m;};
const gcd=(a,b)=>{a=abs(a);b=abs(b);while(b)[a,b]=[b,a%b];return a;};
const cache=new Map();
const inv=(a,m)=>{m=abs(m);if(m===1)return 0;a=mod(a,m);let row=cache.get(m);if(!row)cache.set(m,row=new Map());if(row.has(a))return row.get(a);
let [s,t,x,y]=[a,m,1,0];while(t){const q=Math.floor(s/t);[s,t,x,y]=[t,s-q*t,y,x-q*y];}
assert(s===1,"unit");row.set(a,mod(x,m));return mod(x,m);};
const vv=(a,q)=>mod(a,q);
let crt=0,back=0,negk=0,negalpha=0,sharedp=0,sharedt=0,wrongp=0,wrongt=0,rec=0,scale=0;
for(const [r,p,t1,t2] of [[3,5,7,11],[5,7,11,13],[7,11,13,17],[11,13,17,19]]){
 const Q=r*p,T=t1*t2,R=r*t1,Pp=p*t2,P=p*t1,N=Q*T;
 for(const k of [-19,-17,-13,-9,-8,-4,-2,2,4,8,9,13,17,19])if(gcd(k,N)===1){
   assert((k*inv(k,R)+R*inv(R,k)-1)%(k*R)===0);rec++;
   for(const j of [1,2,4,9,17,p,t2,p*p,t2*t2,p*t2,p*p*t2,2*p*t2,41].filter(j=>gcd(j,R)===1&&gcd(j,k)===1)){
     const c=Pp*j;
     for(const A of [2,4,16,58,62,74].filter(A=>gcd(A,N*k)===1)){
       for(const z0 of [1,2,3,5,11,17,19,c-1,c-2,c-3].filter(z=>z>0&&z<c&&gcd(z,c)===1)){
         for(const u of [-13,-11,-4,-2,-1,1,2,4,11,13].filter(u=>gcd(u,Q)===1))for(const eps of [-1,1]){
           const al0=mod(k*z0+eps*c*inv(Pp,k),k*c), b0=mod(r*A*inv(R*z0,c)+t2*j*u*inv(T,Q),r*c);
           for(const off of [-1,0,1]){
             const al=al0+off*abs(k*c),b=b0+off*r*c;
             const x=(al-eps*j)/k,Y=t1*b;
             assert(Number.isSafeInteger(x));
             const D=(x*Y-A)/j;
             assert(Number.isSafeInteger(D));
             const Yp=eps*Y+k*D;
             assert(gcd(x,j)===1&&gcd(al,c)===1);
             assert(Y%t1===0&&Yp%t2===0&&(Y-j*u)%r===0&&(Yp-al*u)%p===0,"all true flags");
             assert(Y!==0&&Yp!==0&&Y-j*u!==0&&Yp-al*u!==0,"zero carrier");
             assert(al*Y-j*Yp===k*A,"integer identity");
             const z=mod(al*inv(k,c),c);
             assert(mod(al-k*z-eps*c*inv(Pp,k),k*c)===0);
             assert(mod(b-r*A*inv(R*z,c)-t2*j*u*inv(T,Q),r*c)===0);
             crt++;back+=2;if(k<0)negk++;if(al<0)negalpha++;
             if(j%p===0){
                sharedp++;
                const b2=b+r*t2*j,Y2=t1*b2,D2=(x*Y2-A)/j,Yp2=eps*Y2+k*D2;
                assert((Y2-j*u)%r===0&&Yp2%t2===0);
                assert((Yp2-al*u)%p!==0&&mod(b2-r*A*inv(R*z,c)-t2*j*u*inv(T,Q),r*c)!==0);
                wrongp++;
             }
             if(j%t2===0){
                sharedt++;
                const b2=b+r*p*j,Y2=t1*b2,D2=(x*Y2-A)/j,Yp2=eps*Y2+k*D2;
                assert((Y2-j*u)%r===0&&(Yp2-al*u)%p===0);
                assert(Yp2%t2!==0&&mod(b2-r*A*inv(R*z,c)-t2*j*u*inv(T,Q),r*c)!==0);
                wrongt++;
             }
           }
         }
       }
     }
   }
 }
 for(const s of [20,40,75])for(const A of [30,100,800])for(const W of [s,s*s])for(const V of [s,s*s,s*s*s])for(const B of [s,s*s])for(const k of [2,5,8]){
   const Bstar=k*k*N/B,Vstar=Q*Q*T/V;
   const Cstar=Math.sqrt(A*W*V)/(Q*Math.sqrt(T)),J=Math.sqrt(A*Bstar*Vstar)/(Pp*Math.sqrt(R));
   const ratio=(Cstar*J/A)*(Math.sqrt(P)/t1)*(B/k)*Math.sqrt(N)/(Q*Math.sqrt(T*R));
   const expect=Math.sqrt(W*B)/(R*Math.sqrt(Pp));
   assert(Math.abs(ratio/expect-1)<1e-12);scale++;
 }
}
const soft=1500+500+100+1000; // omega 3/2, upsilon 1/2, V, N1/V 1/2, all over 4,000,000
const tails=800,etaMin=5200,margin=soft+tails-etaMin;assert(soft===3100&&margin===-1300);
let widths=0;
for(const s of [145000,147655])for(const g of [27200,40000])for(const eta of [1300,4700]){
 const xWidth=500000-(s+g+eta+275)/2;
 assert(xWidth>400000);widths++;
}
console.log(JSON.stringify({crt,back,negk,negalpha,sharedp,sharedt,wrongp,wrongt,rec,scale,widths,den:4000000,soft,tails,margin}));
