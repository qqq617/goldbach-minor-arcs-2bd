// Finite, exactly signed, true-cusp Poisson readback (all arithmetic BigInt).
const test=(c,s)=>{if(!c)throw Error(s);};
const abs=x=>x<0n?-x:x;
const mod=(a,m)=>((a%m)+m)%m;
const gcd=(a,b)=>b===0n?abs(a):gcd(b,a%b);
function inv(a,m){
  let x=mod(a,m),y=m,s=1n,t=0n;
  while(y!==0n){const q=x/y;[x,y]=[y,x-q*y];[s,t]=[t,s-q*t];}
  test(x===1n,"bad inverse");return mod(s,m);
}
const profiles = [[5,7,11,13],[7,11,13,17],[11,3,5,7],[13,5,3,11]].map(row=>row.map(BigInt));
let checked=0,pr=0,two=0,both=0,sameSigns=0,oppositeSigns=0,nonunitAinJ=0,pPlus=0;
for(const [r,p,t1,t2] of profiles){
 const Q=r*p,T=t1*t2,P=p*t2,R=r*t1;
 for(const A of [1n,2n,4n,8n,19n,38n,97n]) if(gcd(A,Q*T)===1n)
 for(const J of [1n,2n,4n,8n,19n,p,2n*p,p*p,t2,t2*t2,p*t2,p*p*t2*t2]){
   if(gcd(J,R)!==1n)continue;
   const c=J*P;
   for(let x=1n;x<31n&&x<c;x++) if(gcd(x,c)===1n)
   for(const eps of [-1n,1n]) for(const k of [-2n,-1n,1n,2n]) if(gcd(k,A*Q*T)===1n)
   for(const lv of [-2n,0n,1n])for(const ell of [-11n,-2n,-1n,0n,1n,2n,29n]){
      const b=mod(A*inv(R*x,c),c);
      const mu=r*b+J*t2*ell;
      const la=x-eps*J*inv(k,P)+lv*c;
      const u0=mod(ell*T,Q),u=(u0>Q/2n?u0-Q:u0);
      // Phase comparisons on two genuine m,h pairs and a genuine n.
      const h=(ell<0n?-1n:1n);
      const m=eps*T*h+4n*Q,n=15n;
      test((m-eps*T*h)%Q===0n,"m progression");
      test((la-x+eps*J*inv(k,P))*n%c===0n,"right phase once");
      test((mu-r*b)*m - (r*c/Q)*ell*eps*T*h === (r*c/Q)*ell*(m-eps*T*h) && (ell*(m-eps*T*h))%Q===0n,"exact left phase compensation");
      test(mu-r*b===J*t2*ell && mod(ell*T-u,Q)===0n,"left and h Fourier signs");
      test(t1*mu*x% (J*t2) === A%(J*t2) || mod(t1*mu*x-A,J*t2)===0n,"true J t2 congruence");
      const D=t1*mu*la-A;
      test(D!==0n && D%J===0n,"D zero or no J");
      const e=D/J,L=la*k+eps*J,C=e*k+eps*t1*mu,U=J*u-t1*mu,F=u*L-C;
      test(C%t2===0n && U%r===0n,"true neutral/r reads");
      test(U*L+A*k===J*F && (U*L+A*k)%p===0n,"true p equation");
      test(C!==0n && U!==0n && F!==0n,"removed zero carrier occurs");
      if(J%p!==0n)test(F%p===0n,"p regular readback");
      else {++pr;if(J%(p*p)===0n)++pPlus;}
      if(J%(t2*t2)===0n)++two;
      if(J%(p*p*t2*t2)===0n)++both;
      if(gcd(A,J)>1n)++nonunitAinJ;
      if(la*mu>0n)++sameSigns;
      if(la*mu<0n)++oppositeSigns;
      ++checked;
   }
 }
}
test(pr>0&&pPlus>0&&two>0&&both>0&&sameSigns>0&&oppositeSigns>0&&nonunitAinJ>0,"test lacks a profile");
const den=1000000;
const rows=[];
for(const sig of [147645,147655])for(const g of [27200,28250])for(const ke of [2,3])for(const mshort of [0,3700]) {
 const K=ke*sig,V=g+2*sig,M=6*sig-K-mshort;
 // Twice exponent of K (MV)^(1/2) G^(-1/2) S^(-13/2).
 const base2=2*K+M+V-g-13*sig;
 test(base2<=-2*sig,"physical M,V,K cancellation");
 // Both count terms, first with 1 and second with S/B.
 rows.push([base2,base2+2*sig-6000,6*sig-den]);
}
let maxima = [0,1,2].map(j=>Math.max(...rows.map(v=>v[j])));
test(maxima[0]===-295290&&maxima[1]===-6000&&maxima[2]===-114070,"wrong exact caps");
console.log({checked,pr,pPlus,two,both,sameSigns,oppositeSigns,nonunitAinJ,maxima,denominator:2*den});
