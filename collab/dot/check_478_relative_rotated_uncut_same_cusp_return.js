"use strict";
const ok=(v,m)=>{if(!v)throw Error(m)};
const mod=(a,q)=>(a%q+q)%q;
function gcd(a,b){a=Math.abs(a);b=Math.abs(b);while(b)[a,b]=[b,a%b];return a;}
function inv(a,q){if(q===1)return 0;let b=q,s=1,t=0;a=mod(a,q);while(b){const k=Math.floor(a/b);[a,b]=[b,a-k*b];[s,t]=[t,s-k*t];}ok(a===1,"not an inverse");return mod(s,q);}
const phase=(a,q)=>{const x=2*Math.PI*mod(a,q)/q;return [Math.cos(x),Math.sin(x)];};
const mul=(z,v)=>[z[0]*v[0]-z[1]*v[1],z[0]*v[1]+z[1]*v[0]];
const add=(z,v)=>{z[0]+=v[0];z[1]+=v[1];};
const scale=(z,c)=>z.map(x=>x*c);
const close=(z,v,m)=>ok(Math.hypot(z[0]-v[0],z[1]-v[1])<1e-8,m);
const r=2,p=3,t1=5,t2=7,Q=r*p,T=t1*t2,N=Q*T,R=r*t1,P=p*t2;
const iR=P*inv(P,R), iQ=T*inv(T,Q), units=[1,5], hs=[-4,-1,2,5], ws=[2,-1,3,-2];
const aliases=[-21,-14,-11,-7,-5,-3,-1,0,1,2,5,7,13];
const zn=(n,D,t)=>(t*(n%t===0)-1+(D%t===0))/t;
let lifts=0,crt=0,fourier=0,shared=0,repeated=0,zeros=0,nontriv=0,draws=0,cmzero=0;
for(const A of [11,121,143])for(const g of [1,11,13].filter(g=>A%g===0))
for(const d of [1,11,13].filter(d=>A%(g*d)===0)){
  const a=A/(g*d), k=17;
  for(const w of [1,2,3,5,7,9,11,16,25,35,49,63,77,125,137,147])
  for(const D of [-23,-13,-7,-4,-1,0,1,2,5,9,17,21].filter(D=>gcd(D,w)===1))
  for(const s of [-1,1]){
    const cmod=N*w,c0=mod(-a*inv(D,w),w),D1=D+s*k*w,F=D+s*k*w*iR;
    const sums=aliases.map(_=>[0,0]);
    for(const u of units){
      let cnt=0, expected=-1;
      if(gcd(F,cmod)===1)
        expected=mod(-a*inv(F,cmod)-g*inv(d,Q)*w*u*iQ,cmod);
      let kh=[0,0];
      for(let i=0;i<hs.length;i++)add(kh,scale(phase(-s*hs[i]*u,Q),ws[i]/Q));
      for(let j=-N+1;j<=0;j++){
        const c=c0+w*j,n=(a+D*c)/w,n1=n+s*k*c;
        ok(Number.isInteger(n)&&D1*c+a===n1*w,"integer determinant");
        if(c===0){cmzero++;ok(w*n===a,"C zero sample");}
        const pHit=(d*n+g*D*u)%p===0, rHit=(d*n1+g*D1*u)%r===0;
        ok(pHit===((D*(c+g*inv(d,Q)*w*u)+a)%(p*w)===0),"p quotient including p|w");
        ok(rHit===((D1*(c+g*inv(d,Q)*w*u)+a)%(r*w)===0),"r quotient including r|w");
        const n2=n%t2===0,n1h=n1%t1===0;
        const trueAll=pHit&&rHit&&n2&&n1h&&D%t2!==0&&D1%t1!==0;
        ok(trueAll===(expected>=0&&mod(c,cmod)===expected),"one passing lift");
        if(trueAll)cnt++;
        const v=zn(d*n,g*D,t2)*zn(d*n1,g*D1,t1);
        if(pHit&&rHit)for(let i=0;i<aliases.length;i++)
          add(sums[i],scale(mul(kh,phase(aliases[i]*c,cmod)),v/N));
        lifts++;
        if(trueAll)crt++;
      }
      ok(cnt===(expected>=0?1:0),"exact single root multiplicity");
    }
    for(let i=0;i<aliases.length;i++){
      const l=aliases[i],res=[0,0];
      if(gcd(l,T)===1&&gcd(F,cmod)===1){
        for(let j=0;j<hs.length;j++)for(const u of units)
          add(res,scale(phase(-(s*hs[j]+l*g*inv(d*T,Q))*u,Q),ws[j]/(N*Q)));
        const z=mul(res,phase(-l*a*inv(F,cmod),cmod));close(sums[i],z,"signed factor");
      }else close(sums[i],[0,0],"local Fourier zero or empty");
      if(gcd(l,T)>1)zeros++;
      if(Math.hypot(...sums[i])>1e-11)nontriv++;
      fourier++;
      if(gcd(N,w)>1)shared++;
      if([2,3,5,7].some(q=>w%(q*q)===0))repeated++;
      for(const m of [1,2,5,11,50])if(gcd(F,cmod)===1){
        const left=mod(m*D-l*a*inv(F,cmod),cmod);
        const right=mod(m*F-l*a*inv(F,cmod)-m*s*k*inv(P,R)*(cmod/R),cmod);
        ok(left===right,"exact m Fourier phase sign");draws++;
      }
    }
  }
}
let directVor=0,directCRT=0,directUnit=0;
const Uq=[1,5],cp=(x,q)=>x%q===0?q-1:-1;
for(const d of [1,11,13,121])for(const D of [-151,-37,-7,-1,0,1,2,5,7,13,49,77,151]){
  let unitsum=0;
  for(const b of [1,t1,t2,T]){
    const q=Q*b, tp=T/b;
    for(let l=0;l<b;l++)if(gcd(l,b)===1){
      for(const z of Uq){
        const U=tp*(z*b+l*Q),nu=-d*inv(U,q);
        const lhs=mod(-D*inv(tp*nu,q),q),rhs=mod(D*inv(d,q)*(z*b+l*Q),q);
        ok(lhs===rhs,"direct inverse-Voronoi sign");directVor++;
        ok(rhs===mod(D*inv(d,Q)*z*b+D*inv(d,b)*l*Q,q),"actual Q/b phase split");directCRT++;
      }
    }
    // Ramanujan sum by local product, with the same unit-rescaling at b.
    const cb=(b%t1===0?cp(D,t1):1)*(b%t2===0?cp(D,t2):1);
    const mu=b===1||b===T?1:-1;
    unitsum+=mu*cb*(tp%t1===0?t1-1:1)*(tp%t2===0?t2-1:1);
  }
  ok(unitsum===(gcd(D,T)===1?T:0),"actual b unit inclusion-exclusion");directUnit++;
}
console.log({directVor,directCRT,directUnit,lifts,crt,fourier,shared,repeated,zeros,nontriv,draws,cmzero});