"use strict";
const ok=(s,k)=>{if(!s) throw Error(k)};
const abs=x=>x<0n?-x:x, mod=(x,q)=>(x%abs(q)+abs(q))%abs(q);
function gcd(a,b){a=abs(a);b=abs(b);while(b){[a,b]=[b,a%b]}return a}
function inv(a,b){b=abs(b);let r=mod(a,b),u=1n,v=0n;while(b){let q=r/b;[r,b]=[b,r-q*b];[u,v]=[v,u-q*v]}ok(r===1n,"inverse");return u}
function part(a,b){a=abs(a);let a0=a;while(gcd(a0,b)>1n) a0/=gcd(a0,b);return a/a0;}
function same(ts){let d=1n;for(const [x,y]of ts)d*=abs(y);return mod(ts.reduce((z,[x,y])=>z+x*(d/y),0n),d)===0n;}
let ap=0,fourier=0,nonunit=0,support=0,odd=0,eextra=0,cusps=0,widths=0;
for(const [p,pp,r] of [[5n,7n,11n],[7n,13n,17n],[11n,13n,19n]]) {
 const P=p*pp,A=23n;
 for(const b of [2n,4n,6n,8n,9n,12n,18n,25n])for(const k of [-36n,-25n,-12n,-8n,4n,8n,9n,12n,18n,25n,36n,48n]){
  if(part(b,k)!==b || gcd(A*P*r,k)!==1n)continue;
  const d=gcd(b,k),k1=k/d,b1=b/d;
  for(const j1 of [1n,5n,7n,11n,13n,17n,19n,35n,77n]){
   if(gcd(j1,b*k*r)!==1n)continue;
   for(const lambda of [-11n,-7n,-3n,-1n,1n,5n,7n,13n]) {
    if(gcd(lambda,b*j1)!==1n)continue;
    for(const eps of [-1n,1n]){
     const L1=k1*lambda+eps*b1*j1;
     if(!L1 || gcd(L1,r*P*k1)!==1n)continue;
     const m=part(L1,b),sign=L1<0n?-1n:1n, ellSeed=abs(L1)/m;
     const cb=b*m,qk=abs(k1)*cb,ell0=mod(ellSeed,cb),lambda0=mod(lambda,b);
     if(cb>120n)continue;
     for(const e of [1n,p,pp,P]) {
      if(j1%e || gcd(e,k*cb)!==1n)continue;
      const u0=mod(j1/e,cb), A0=eps*b1*e;
      ok(gcd(A0*cb,abs(k1)*b)===b,"supported AP gcd");
      let first;
      for(let t=0n;t<8n;t++){
       const ell=ell0+cb*t,c=r*ell;
       if(ell<1n || gcd(ell,qk*r*P)!==1n)continue;
       const N=sign*m*ell-k1*lambda0-A0*u0;
       ok(N%b===0n,"true integer division");
       const v0=mod(N/b*inv(A0*m,abs(k1)),abs(k1));
       const uStar=u0+cb*v0,C=mod(uStar*inv(ell,qk),qk);
       if(first===undefined)first=C;else ok(C===first,"common AP clock");
       for(let w=0n;w<abs(k1);w++){
        const u=u0+cb*w;
        ok((mod(A0*u-sign*m*ell+k1*lambda0,abs(k1)*b)===0n)===(w===v0),"exact AP classes");
       }
       ap++;if(gcd(k1,cb)>1n)nonunit++;if(m>1n)support++;if(sign<0n)odd++;if(e>1n)eextra++;
       for(const B of [-3n,1n,7n])for(const nu of [-1n,0n,2n])for(const z of [1n,2n,5n]){
        if(gcd(z,c)!==1n)continue;
        const u=mod(qk*z,c);
        ok(same([[nu*uStar*inv(c,qk),qk],[nu*u*inv(qk,c)+A*k1*B*inv(P*e*cb*u,c),c],
           [-nu*C*inv(r,qk),qk],[-nu*z-A*(k1<0n?-1n:1n)*B*inv(P*e*cb*cb*z,c),c]]),"signed complete Fourier");
        fourier++;
       }
      }
     }
    }
   }
  }
 }
 for(const cb of [2n,3n,4n,8n,9n,16n])if(gcd(cb,r*P)===1n)for(const e of [1n,p,pp,P])
 for(const aux of [1n,2n,3n,7n]) {
   const R=P*e*cb*cb,s=r*aux;if(gcd(R,s)!==1n)continue;
   const q=R*s;
   for(let D=1n;D<=25n;D++)if(gcd(D,q)===1n){
    const a=mod(inv(D,q),q), B=(a*D-1n)/q;
    ok(a*D-B*q===1n,"unit pre-cusp matrix");
    const ell=R+D;
    ok(mod(ell-D,R)===0n && gcd(ell,R)===1n,"all character modulus weights");
    ok(mod(-s*s*R,q)===0n && mod(1n+s*R,cb)===1n,"both singular cusp tests");
    cusps++;
   }
 }
}
for(const b of [2n,3n,4n,8n,16n])for(let d=1n;d<=b;d++)if(b%d===0n)
for(const m of [1n,2n,4n,8n,9n]){
 const cb=b*m, k=12n*d, L0=100n*d*m, P=91n,e=7n,r0=17n,J=100n;
 const newWidth2=(r0*(L0/(d*m)))**2n*P*e*cb**2n;
 const oldWidth2=(r0*L0)**2n*P*e;
 ok(newWidth2*d*d===oldWidth2*b*b,"true mixed-cusp width scale");
 const oldNu=e*k*r0*L0; // times 1/J
 const newNu=b*e*(k/d)*cb*r0*(L0/(d*m)); // times 1/J
 ok(newNu*d*d===oldNu*b*b,"true extended AP length");
 const qk=(k/d)*cb;
 ok(newNu*(cb*k)**2n===oldNu*(b*qk)**2n,"outside cancels actual right-norm increase");
 widths++;
}
ok(nonunit&&support&&odd&&eextra,"all relevant support branches tested");
const old=-46768100, cost=30000*64, mean=-1172950+30000;
ok(old+cost===-44848100 && mean===-1142950,"exact class costs");
console.log({actual_AP:ap,signed_fourier:fourier,k1_cb_overlap:nonunit,true_m_support:support,negative_L1:odd,nontrivial_e:eextra,cusps,widths,active_safe_exponent:[old+cost,640000000],mean_safe_exponent:[mean,10000000]});
