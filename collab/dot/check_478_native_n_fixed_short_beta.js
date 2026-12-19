(() => {
 const mod=(a,n)=>((a%n)+n)%n,gcd=(a,b)=>b?gcd(b,a%b):Math.abs(a);
 const inv=(a,n)=>{if(n===1)return 0;let x=1,y=0,b=n;a=mod(a,n);while(b){const q=Math.floor(a/b);[a,b]=[b,a-q*b];[x,y]=[y,x-q*y];}if(a!==1)throw Error("inv "+a+" mod "+n);return mod(x,n);};
 const check=(x,s)=>{if(!x)throw Error(s);};
 let phases=0,pairs=0,cross=0, shared=0,outside=0,minSpacing=Infinity,corners=0,exceptional=Infinity;
 for(const [r,p,t1,t2] of [[1009,1013,1019,1021],[1031,1061,1033,1097],[1091,1103,1093,1109]])for(const G of [5,9,13,19,22]){
   const R=r*t1,N=r*p*t1*t2, all=[];
   for(const eta of [1,r,p,t1,t2]){
     const gamma=gcd(eta,R), R2=R/gamma,E=eta/gamma, records=[];
     for(const sign of [-1,1])for(let K=G;K<2*G;K++){
       const k=sign*K,C=inv(R2,K),leftNum=mod(E*inv(k,R2),R2), reduced=-sign*E*C;
       check(gcd(reduced,K)===1&&gcd(k,N)===1,"actual true-prime modulus units");
       check(mod(K*leftNum-reduced*R2-sign*E,K*R2)===0,"reciprocity scaled");
       phases++;shared+=+(gamma>1);outside+=+(eta>1&&gamma===1);
       records.push({num:leftNum,k,K,reduced});
     }
     for(let i=0;i<records.length;i++)for(let j=0;j<i;j++){
       const p=records[i],q=records[j];
       const rationalGap=mod(p.reduced*q.K-q.reduced*p.K,p.K*q.K);
       check(rationalGap>0,"small rational frequency uniqueness");
       const gap=mod(p.num-q.num,R2), sep=Math.min(gap,R2-gap)/R2;
       check(sep*G*G>=1/8,"actual separated circle frequencies");
       minSpacing=Math.min(minSpacing,sep*G*G);pairs++;cross+=+(p.k*q.k<0);
     }
   }
 }
 const M=4_000_000, worst=[-Infinity,-Infinity,-Infinity];
 for(const s of [580000,590620])for(const g of [108800,160000])for(const H of [563200,s]){
    const base=3*s+H/2-M/2-g/2+12000;
    for(const [t,e0] of [504000,56000,32000].entries()){
      for(const eta of [e0,2*s-g,2*s+g].filter(x=>x>=e0)){
        const b=2*s+g-eta, extra=t===0?218750:t===1?0:-eta/2+1550;
        const E=base+(Math.max(b,2*g)-(2*s+g))/2+extra;
        worst[t]=Math.max(worst[t],E);corners++;
        if(t===0){
          check(2*b<4*s,"actual fourth support below level");
          check(4*s>M/2,"unit fixed-index normal sieve");
          check(8*s-M+(4*s-2*b)>=2*eta,"exceptional combined radius");
          exceptional=Math.min(exceptional,4*s-M/2-g-1000);
        }
      }
    }
 }
 check(worst.join(",")==="-8480,-3230,-5680"&&exceptional===159000,"certified strict corners");
 check(phases&&pairs&&cross&&shared&&outside,"coverage");
 const out={phases,pairs,cross,shared,outside,minSpacing,corners,worst,exceptional,denominator:M};
 if(typeof text==="function")text(out);else console.log(out);
})();