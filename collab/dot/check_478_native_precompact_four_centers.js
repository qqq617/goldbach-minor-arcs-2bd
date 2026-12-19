// Exact native finite-C projective flag, overlap, derivative and scale checks.
// Reads/writes no data; executable directly in V8 or Node.
(() => {
 const mod=(x,n)=>((x%n)+n)%n, gcd=(a,b)=>b===0?Math.abs(a):gcd(b,a%b);
 const inv=(a,n)=>{for(let x=1;x<n;x++)if(mod(a*x,n)===1)return x;throw new Error("inverse");};
 const check=(x,s)=>{if(!x)throw new Error(s);};
 const idx=[0,1,2,3], P=[3,5,7,11], names=["p","r","t2","t1"];
 const Avals=[16,26,32,38,52,64,76,104], Dmax=15;
 let rows=0, dgt1=0, signedRows=0, negD=0, active=0, neutrals=0, centers=0, hole=0, real=0;
 for(const A of Avals) for(let n=-21;n<=21;n++) for(let C=1;C<=22;C++) for(let x=-23;x<=23;x++){
   if(mod(n*x-A,C)!==0)continue;
   const D=(n*x-A)/C, g=gcd(n,C);
   const divs=Array.from({length:g},(_,i)=>i+1).filter(d=>g%d===0&&d<=Dmax);
   check(A%g===0,"g|A");
   for(const d of divs){
     const a=-x,b=D,c=C/d,e=-n/d;
     check(a*e-b*c===A/d,"matrix det");
     const V=139,W=251,Q=P[0]*P[1],N=P.reduce((a,b)=>a*b),T=P[2]*P[3];
     const sL=Math.sqrt(d*Q/V),sR=Math.sqrt(N/W),A0=Math.sqrt(A/d);
     const cc=c*sL*sR/A0, xx=(a*sR)/(sL*A0*cc), zz=e*sL/(sR*A0*cc);
     const Cstar=Math.sqrt(A*W*V)/(Q*Math.sqrt(T));
     const close=(a,b)=>Math.abs(a-b)<1e-8*Math.max(1,Math.abs(a),Math.abs(b));
     check(close(cc,C/Cstar)&&close(xx,-V*x/(Q*C))&&close(zz,-W*n/(N*C)),"Bruhat gauge");
     real++; rows++;dgt1+=+(d>1);negD+=+(D<0);
     for(const k of [-2,-1,1,2]) for(const eps of [-1,1]) for(let u=-4;u<=4;u++){
       if(gcd(k,A*P.reduce((a,b)=>a*b))!==1&&gcd(k,P.reduce((a,b)=>a*b))!==1)continue;
       const n1=n+eps*k*C,D1=D+eps*k*x,F=n+u*D,F1=n1+u*D1;
       const marks=[mod(F,P[0])===0,mod(F1,P[1])===0,mod(n,P[2])===0,mod(n1,P[3])===0];
       for(const i of idx){
         const p=P[i], v=i%2===0?0:-eps*k, w=i<2?mod(u*inv(d,p),p):0;
         const y=a*v+b,z=c*v+e;
         check((mod(y,p)!==0||mod(z,p)!==0),"projective nonzero");
         check((mod(z-w*y,p)===0)===marks[i],"projective carrier");
       }
       signedRows++;
       if(gcd(u,Q)===1&&marks[0]&&marks[1]){
         active++;
         check(n!==0&&n1!==0&&D!==0&&D1!==0&&F!==0&&F1!==0,"six nonzero carriers");
         for(const [t,ni,Di] of [[P[2],n,D],[P[3],n1,D1]]){
           const nn=+(mod(ni,t)===0),dd=+(mod(Di,t)===0);
           check(nn+dd<=1,"neutral non-overlap");
           check(+(nn+dd===0)===1-nn-dd,"neutral included-prime expansion");
           hole+=nn+dd;neutrals++;
         }
       }
       if((signedRows&31)===0){
         let sum=0;
         for(let mask=0;mask<16;mask++){
           let term=1;
           for(const i of idx)if(mask>>i&1)term*=+(marks[i])*(P[i]+1)-1;
           sum+=term;
         }
         check(sum===P.reduce((a,b)=>a*(b+1),1)*+(marks.every(Boolean)),"ANOVA");
         centers++;
       }
     }
   }
 }
 let overlaps=0, overlapKinds=[0,0];
 for(const d of [1,2,3,4,6,8,9,12]){
   const P=[13,17,19,23], Q=P[0]*P[1];
   for(let omit=0;omit<4;omit++)for(let u=-18;u<=18;u++)for(let v=-18;v<=18;v++)for(let b=-20;b<=20;b++){
     if(Math.abs(d*b)+Math.abs(u-v)>=Q || Math.abs(b)>=P[2]*P[3])continue;
     if(P.some((p,i)=>i!==omit&&mod(i<2?d*b-(v-u):b,p)!==0))continue;
     const target=omit<2?P[1-omit]:P[5-omit];
     if(omit<2)check(b===0&&mod(v-u,target)===0,"one moving left overlap");
     else check(d*b===v-u&&mod(v-u,target)===0,"two moving left overlap");
     overlaps++;overlapKinds[+(omit>=2)]++;
   }
 }
 // Monomial labels (x degree, z degree, number c^-2, c-log derivative,
 // dx order, dz order). Iterate all words, overestimating by not cancelling.
 const fields=[
   [[0,0,0,"x"]],[[0,0,0,"z"]],
   [[0,0,0,"c"],[1,0,0,"x"]],[[0,0,0,"c"],[0,1,0,"z"]],
   [[1,0,0,"c"],[2,0,0,"x"],[0,0,1,"z"]],
   [[0,1,0,"c"],[0,2,0,"z"],[0,0,1,"x"]]
 ];
 let fieldWords=0,monomials=0, maxDerivativeWeight=0;
 function extend(word,depth){
   if(depth===4)return;
   for(const field of fields){
     let next=new Map();
     for(const [a,b,s,j,m,n] of word)for(const [ax,bz,sc,der] of field){
       const A=a+ax,B=b+bz,C=s+sc;
       const push=t=>next.set(t.join(","),t);
       push([A,B,C,j+(der==="c"),m+(der==="x"),n+(der==="z")]);
       if(der==="x"&&a)push([A-1,B,C,j,m,n]);
       if(der==="z"&&b)push([A,B-1,C,j,m,n]);
       if(der==="c"&&s)push([A,B,C,j,m,n]);
     }
     for(const [a,b,s,j] of next.values()){
       const weight=a+b+2*s+j;
       check(weight<=2*(depth+1),"derivative weighted degree");
       maxDerivativeWeight=Math.max(maxDerivativeWeight,weight);monomials++;
     }
     fieldWords++;
     extend([...next.values()],depth+1);
   }
 }
 extend([[0,0,0,0,0,0]],0);
 // Exponents in 4,000,000ths, including derivative/arch and overlap.
 const units=4_000_000, theta=437_500;
 let cornerTests=0,worst=[-Infinity,-Infinity,-Infinity,-Infinity],worstAbs=-Infinity;
 for(const sig of [580000,590620])for(const G of [108800,160000])for(const eta of [-492000,0,5200])
 for(const piof of [-5000,1450])for(const hd of [0,1]){
    const X=Math.max(0,eta), L1=5000+9*X, harmonic=1800, hsoft=80*hd;
    for(let i=0;i<=3;i++){
      let E=-units/2+theta+i*sig+L1+harmonic+piof;
      if(i===3)E+=-sig/2+hsoft;
      if(i===1)E+=550;
      if(i===0)E+=(sig+G+3100)/2;
      worst[i]=Math.max(worst[i],E);cornerTests++;
    }
    const F=-16_000+X+1_600+160+harmonic+piof;
    worstAbs=Math.max(worstAbs,F);
 }
 check(worst[3]===-30820&&Math.max(...worst)===-30820,"proper degrees margin");
 check(worstAbs===-5790,"g tail margin");
 check(active>0&&hole>0&&overlapKinds.every(x=>x>0)&&dgt1>0&&negD>0,"nonvacuity");
 const output={rows,dgt1,signedRows,negD,active,neutrals,centers,hole,real,overlaps,overlapKinds,fieldWords,monomials,maxDerivativeWeight,cornerTests,worst,worstAbs,denominator:units};
 if(typeof text==="function")text(output); else console.log(output);
})();
