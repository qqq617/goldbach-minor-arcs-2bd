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
let crt=0,back=0,negk=0,negalpha=0,sharedp=0,sharedt=0,wrongp=0,wrongt=0,rec=0,scale=0,auxg=0,twotags=0,nontrivf=0,splitpower=0,wrongperiod=0;
for(const [r,p,t1,t2] of [[3,5,7,11],[5,7,11,13],[7,11,13,17],[11,13,17,19]]){
 const Q=r*p,T=t1*t2,R=r*t1,Pp=p*t2,P=p*t1,N=Q*T;
 for(const k of [-19,-17,-13,-9,-8,-4,-2,2,4,8,9,13,17,19])if(gcd(k,N)===1){
   assert((k*inv(k,R)+R*inv(R,k)-1)%(k*R)===0);rec++;
   for(const j of [1,2,3,4,5,7,8,9,17,p,t2,p*p,t2*t2,p*t2*Math.min(abs(k),27),p*p*t2,2*p*t2,41,abs(k),abs(k)*abs(k),3*p*t2].filter(j=>gcd(j,R)===1)){
     const c=Pp*j,f=gcd(k,j),k0=k/f,j0=j/f,ii=Pp*inv(Pp,k),tau=(1-ii)/k,ss=gcd(k0,j);
     assert(Number.isSafeInteger(tau)&&k*j0===k0*j);
     for(const A of [2,58].filter(A=>gcd(A,N*k)===1)) for(const a of [1,2,8,17].filter(a=>gcd(a,N)===1)) for(const delta of [1,2,16,19].filter(delta=>gcd(delta,N)===1)){
       for(const z0 of [1,2,5,c-1,c-2].filter(z=>z>0&&z<c&&gcd(z,c)===1)){
         for(const u of [-4,-1,1,4].filter(u=>gcd(u,Q)===1))for(const eps of [-1,1]){
           const al0=mod(k0*z0+eps*j0*ii,k0*c), b0=mod(r*A*inv(R*z0,c)+t2*j*delta*u*inv(a*T,Q),r*c);
           for(const off of [-1,0,1]){
             const al=al0+off*abs(k0*c),b=b0+off*r*c;
             const x=(al-eps*j0)/k0,Y=t1*b,Z=f*al;
             assert(Number.isSafeInteger(x));
             const D=(x*Y-A)/j;
             assert(Number.isSafeInteger(D));
             const Yp=eps*Y+k*D;
             assert(gcd(x,j)===1&&gcd(Z,Pp)===1&&Z===k*x+eps*j);
             assert(Y%t1===0&&Yp%t2===0&&(a*Y-delta*j*u)%r===0&&(a*Yp-delta*Z*u)%p===0,"all true flags");
             assert(Y!==0&&Yp!==0&&a*Y-delta*j*u!==0&&a*Yp-delta*Z*u!==0,"zero carrier");
             assert(BigInt(Z)*BigInt(a*Y-delta*j*u)-BigInt(j)*BigInt(a*Yp-delta*Z*u)===BigInt(k*a*A),"integer identity"); if(gcd(a*delta,j)>1)auxg++;if(a>1&&delta>1)twotags++;
             const z=mod(x+eps*j*tau,c);
             assert(z===z0&&mod(al-k0*z-eps*j0*ii,k0*c)===0);if(f>1)nontrivf++;if(ss>1){splitpower++; const zw=z+c/ss;assert(mod(al-k0*zw-eps*j0*ii,c)===0&&mod(al-k0*zw-eps*j0*ii,k0*c)!==0);wrongperiod++;}
             assert(mod(b-r*A*inv(R*z,c)-t2*j*delta*u*inv(a*T,Q),r*c)===0);
             crt++;back+=2;if(k<0)negk++;if(al<0)negalpha++;
             if(j%p===0){
                sharedp++;
                const b2=b+r*t2*j,Y2=t1*b2,D2=(x*Y2-A)/j,Yp2=eps*Y2+k*D2;
                assert((a*Y2-delta*j*u)%r===0&&Yp2%t2===0);
                assert((a*Yp2-delta*Z*u)%p!==0&&mod(b2-r*A*inv(R*z,c)-t2*j*delta*u*inv(a*T,Q),r*c)!==0);
                wrongp++;
             }
             if(j%t2===0){
                sharedt++;
                const b2=b+r*p*j,Y2=t1*b2,D2=(x*Y2-A)/j,Yp2=eps*Y2+k*D2;
                assert((a*Y2-delta*j*u)%r===0&&(a*Yp2-delta*Z*u)%p===0);
                assert(Yp2%t2!==0&&mod(b2-r*A*inv(R*z,c)-t2*j*delta*u*inv(a*T,Q),r*c)!==0);
                wrongt++;
             }
           }
         }
       }
     }
   }
 }
 for(const s of [20,40,75])for(const A of [30,100,800])for(const W of [s,s*s])for(const V of [s,s*s,s*s*s])for(const B of [s,s*s])for(const k of [2,5])for(const a of [1,3,31])for(const delta of [1,2,79]){
   const Bstar=k*k*N/B,Vstar=a*Q*Q*T/(delta*V);
   const Cstar=Math.sqrt(A*W*V)/(Q*Math.sqrt(T)),J=Math.sqrt((A/(a*delta))*Bstar*Vstar)/(Pp*Math.sqrt(R));
   const ratio=(Cstar*J/A)*(Math.sqrt(P)/t1)*(B/(k*a))*Math.sqrt(N)/(Q*Math.sqrt(T*R));
   const expect=Math.sqrt(W*B)/(R*Math.sqrt(Pp));
   assert(Math.abs(a*delta*ratio/expect-1)<1e-12);scale++;
 }
}
const soft=1500+500+100+1000; // omega 3/2, upsilon 1/2, V, N1/V 1/2, all over 4,000,000
const tails=800,etaMin=5200,margin=soft+tails-etaMin;assert(soft===3100&&margin===-1300);
let widths=0;
for(const s of [145000,147655])for(const g of [27200,40000])for(const eta of [1300,4700]){
 const xWidth=500000-(s+g+eta+275)/2;
 assert(xWidth>400000);widths++;
}
let endpoints=0;
for(const a of [1n,2n,100n,100000000n])for(const d of [1n,2n,300n,10000000000n])for(const X0 of [1n,400n,100000000n])for(const S of [1n,3n,100000n]){
 const lhs=(X0+d)*(d*S+a),rhs=d*S*X0+d*d*S+a*X0+a*d;
 assert(lhs===rhs); assert(rhs<=4n*a*d*d*S*X0);endpoints++;
}
assert(nontrivf>0&&splitpower>0&&wrongperiod===splitpower);
console.log(JSON.stringify({crt,back,negk,negalpha,sharedp,sharedt,wrongp,wrongt,rec,scale,auxg,twotags,nontrivf,splitpower,wrongperiod,endpoints,widths,den:4000000,soft,tails,margin}));
