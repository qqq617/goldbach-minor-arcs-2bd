// Finite CRT/old-gauge checks and exact exponent corners for native n-fixed nonunit beta.
"use strict";
const assert=(x,m)=>{if(!x)throw Error(m||"assert");};
const gcd=(a,b)=>{a=Math.abs(a);b=Math.abs(b);while(b)[a,b]=[b,a%b];return a;};
const mod=(a,m)=>((a%m)+m)%m;
const invMap=new Map(); const inv=(a,m)=>{if(m===1)return 0;a=mod(a,m);let row=invMap.get(m);if(!row)invMap.set(m,row=new Map());if(row.has(a))return row.get(a);for(let i=1;i<m;i++)if(mod(a*i,m)===1){row.set(a,i);return i;}throw Error("not a unit");};
const product=(a)=>a.reduce((v,x)=>v*x,1);
const units=(n)=>Array.from({length:n},(_,i)=>i).filter(i=>gcd(i,n)===1);
const mat=(a,b)=>[a[0]*b[0]+a[1]*b[2],a[0]*b[1]+a[1]*b[3],a[2]*b[0]+a[3]*b[2],a[2]*b[1]+a[3]*b[3]];
const adj=a=>[a[3],-a[1],-a[2],a[0]];
const det=a=>a[0]*a[3]-a[1]*a[2];
const atkin=(q,e)=>{const s=q/e;const a=s===1?1:inv(e,s);const c=(e*a-1)/s;return [e*a,1,q*c,e];};
function compare(A,B,e,q){const M=mat(A.map(BigInt),adj(B.map(BigInt))),E=BigInt(e),Q=BigInt(q);assert(M.every(v=>v%E===0n),"integrality");const g=M.map(v=>v/E);assert(det(g)===1n&&g[2]%Q===0n,"normalizer coset");}
let flip=0,noflip=0,twomarks=0,gram=0,grams2=0,coeff=0;
for(const primes of [[3,5,7,11],[5,7,11,13],[7,11,13,17],[11,13,17,19]]){
  const N=product(primes);
  for(let mask=0;mask<16;mask++){
    const E=product(primes.filter((p,i)=>(mask>>i)&1));
    for(const p of primes){
      const q=N/p;
      const M=atkin(N,E),theP=atkin(N,p);
      assert(theP[0]%p===0&&theP[2]%p===0);const deg=[theP[0]/p,theP[1],theP[2]/p,theP[3]];
      assert(det(deg)===1&&deg[2]%q===0);
      const sq=mat(theP,theP);
      assert(sq.every(v=>v%p===0)&&sq[2]% (p*N)===0);
      if(E%p){assert(M[2]%p===0);compare(M,atkin(q,E),E,q);compare([M[0],M[1]*p,M[2]/p,M[3]],atkin(q,E),E,q);noflip++;}
      else {compare(M,mat(atkin(N,E/p),theP),E,N);flip++;}
      for(const p2 of primes) if(p2!==p){
        let q1=q,e1=E;
        if(e1%p===0)e1/=p;
        const W=atkin(q1,e1),q2=q1/p2;
        if(e1%p2){compare(W,atkin(q2,e1),e1,q2);compare([W[0],W[1]*p2,W[2]/p2,W[3]],atkin(q2,e1),e1,q2);}
        else compare(W,mat(atkin(q1,e1/p2),atkin(q1,p2)),e1,q1);
        twomarks++;
      }
    }
  }
}
for(const M of [3,5,7,11,13,17,19,23])for(const z of [-2,-1,0,1,2]){
  const G=[M,z,z,M],B=[M,-z,-z,M],D=M*M-z*z; const C=mat(G,B);
  assert(C[0]===D&&C[3]===D&&C[1]===0&&C[2]===0);
  gram++;
  for(const K of [5,9,17])for(const w of [-2,0,2]){
    const H=[K,w,w,K],J=[K,-w,-w,K],D2=K*K-w*w;
    for(let a=0;a<4;a++)for(let b=0;b<4;b++){
      let x=0;
      for(let i=0;i<4;i++)
        x+=G[(a>>1)*2+(i>>1)]*H[(a&1)*2+(i&1)]*B[(i>>1)*2+(b>>1)]*J[(i&1)*2+(b&1)];
      assert(x===(a===b?D*D2:0));
    }
    grams2++;
  }
}
for(const p of [3,5,7,11,13,17,19])for(const lam of [-3,-2,-1,0,1,2,3]){
  const seq=[1,lam,lam*lam-1,lam*lam*lam-2*lam];
  for(let e=1;e<=2;e++)for(let bit=0;bit<=1;bit++)for(let swapped=0;swapped<=1;swapped++){
    const right=bit^swapped;
    // Pairs encode (unnormalized good factor, exponent of sqrt(p)).
    const l=[seq[e-bit],bit];
    const v=[seq[e-right],right];
    assert(l[0]===(e===1?(bit?1:lam):(bit?lam:lam*lam-1)));
    assert(v[0]===(e===1?(right?1:lam):(right?lam:lam*lam-1)));
    coeff++;
  }
}
const e=(x,q)=>[Math.cos(2*Math.PI*mod(x,q)/q),Math.sin(2*Math.PI*mod(x,q)/q)];
let crt=0,exact=0,parseval=0,ap=0;
for(const [p,r] of [[3,5],[5,7],[7,11],[11,13],[13,17]]){
 const Q=p*r, hmax=Math.min(p,r);
 const hh=Array.from({length:2*hmax-1},(_,a)=>a-hmax+1).filter(a=>a!==0);
 for(const d of [1,p,r,Q]){
 const q=Q/d, ud=units(d), uq=units(q), uQ=units(Q), id=inv(d,q), iq=inv(q,d);
 const mu=(d===1||d===Q)?1:-1;
 for(const eps of [-1,1])for(const h of hh){
   const freq=ud.map(u=>mod(-eps*h*u*iq,d));
   // In each selected prime factor the true h-unit complete sum is -1; CRT maps units exactly.
   for(const z of ud)for(const w of uq){
      const u=mod(z*q*iq+w*d*id,Q), ui=inv(u,Q);
      assert(mod(u,d)===z&&mod(u,q)===w);
      for(const j of q===1?[0]:[0,1]){ // linear in j, so these exact coefficients prove the whole progression
        assert(mod(-eps*h*u-d*j*ui,Q)===mod(q*iq*(-eps*h*z)+d*id*(-eps*h*w-d*j*inv(w,q)),Q));
        crt++;
      }
   }
   const parts=freq.map(x=>e(x,d));assert(Math.abs(parts.reduce((s,w)=>s+w[0],0)-mu)<1e-9);
   assert(Math.abs(parts.reduce((s,w)=>s+w[1],0))<1e-9);
   exact++;
 }
 // One independent level- and sign-sensitive numerical check following the exact integer CRT test.
 for(const eps of [-1,1]){
   const a=n=>(n*n%7-2), S=[];let norm=0,cut=0;
   for(let j=0;j<q;j++){
     const direct=[0,0], short=[0,0];
     for(const u of uQ)for(const h of hh){
       const z=e(-eps*h*u-d*j*inv(u,Q),Q);
       for(let i=0;i<2;i++)direct[i]+=a(h)*z[i]/Q;
     }
     for(const u of uq)for(const h of hh){
       const z=e(-eps*h*u*id-j*inv(u,q),q);
       for(let i=0;i<2;i++)short[i]+=mu*a(h)*z[i]/Q;
     }
     assert(Math.abs(direct[0]-short[0])+Math.abs(direct[1]-short[1])<1e-7);
     norm+=direct[0]*direct[0]+direct[1]*direct[1]; S.push(direct);parseval++;
   }
   for(const u of uq){
     const R=[0,0];for(const h of hh){const z=e(-eps*h*u*id,q);for(let i=0;i<2;i++)R[i]+=a(h)*z[i];}
     cut+=(R[0]*R[0]+R[1]*R[1])/(d*d*q);
   }
   assert(Math.abs(norm-cut)<1e-7);
   // Every aD_T unit progression cycles through the actual shorter period.
   for(const step of units(q)) {assert(new Set(Array.from({length:q},(_,i)=>mod(step*i,q))).size===q);ap++;}
 }
 }
}
const thetaNum=28; // 7/64 = 28/256. All exponent output is over 256,000,000.
const den=256000000;
const nmax={reg:[-Infinity],exc:[-Infinity],direct:[-Infinity]};
let corners=0;
for(const s of [145000,147655])for(const g of [27200,40000]){
 assert(g+1000<s); // soft beta cap below S^3
 for(const [b,o] of [[1,0],[1,1],[2,0],[2,1],[2,2]]){
   if(b===1){assert(2*(g+s+1000)<3*s);}
   else {assert(2*(g+1000)<2*s);}
   const E0=896*s-128000000-128*g, base=E0+5120000;
   const c=b===1?-128*s:128*g-256*s;
   const ell=b===1?-128*s:o===0?-256*s:o===1?(-128+thetaNum)*s:-128*s;
   const reg=base+c+ell+14000000+64*Math.max(0,500000-(4-o)*s);
   const exc=reg+thetaNum*(g+(2-b)*s),direct=base+c;
   for(const [name,x] of Object.entries({reg,exc,direct})){
      if(x>nmax[name][0])nmax[name]=[x,s,g,b,o];
      assert(x<0);
   }
   corners+=3;
 }
}
assert(nmax.reg[0]===-14212160); assert(nmax.exc[0]===-9316220);
const out={flip,noflip,twomarks,gram,grams2,coeff,crt,exact,parseval,ap,corners,den,nmax};
console.log(JSON.stringify(out,null,2));