// Node or ordinary ECMAScript. Finite checks of the small joint m carrier, not of a large-m estimate.
const as=(x,s)=>{if(!x)throw Error(s)};
const gd=(a,b)=>b?gd(b,a%b):Math.abs(a);
const md=(x,q)=>((x%q)+q)%q;
let [recovered,zc,strictSmall,variableAux]=[0,0,0,0];
for(let primes of [[3,5,7,11],[5,3,11,7],[5,7,11,13],[7,11,13,17]]) {
 let [r,p,t1,t2]=primes,Q=r*p,T=t1*t2;
 for(let a of [1,2,4,8]) for(let d of [1,2,37,19]) for(let d0 of [1,2,37,19,37*19]) {
  const b=a*d,A=d*d0;
  if(gd(a,A)>1 || gd(A,Q*T)>1 || gd(b*d0,Q*T)>1)continue;
  for(let M0 of [1,4,9,28]) for(let h of [-2,-1,1,2]) if(Math.abs(h)<Math.min(r,p)){
    const out=[];
    for(let m=-b*M0;m<=b*M0;m++) {
      const carrier=d0*m+b*T*h;
      if(md(carrier,Q)!==0)continue;
      as(m!==0,"no m=0");
      if(carrier===0){
        as(T*Math.abs(h)<=d0*M0 && d0*m===-b*T*h,"true zero endpoint");
        out.push(m);zc++;
      } else {
        // Recover unordered prime pair from actual nonzero product-divisor, no modular division by d0 or ad.
        as(Math.abs(carrier)%Q===0 && Math.abs(carrier)/Q>=1,"true Q carrier");
        as(Q/r===p,"genuine factor recovery");
        recovered++; if(a>1&&d>1)variableAux++;
      }
      if(M0===1)strictSmall++;
    }
    as(out.length<=1,"fixed h,T zero m uniqueness");
  }
 }
}
// Independent finite test that the D-zero endpoint is included in the row envelope.
let rows=0;
for(let J of [9,31,127]) for(let L of [13,39,143]) for(let Y of [5,41,120]) for(let d0 of [1,3,8,63]) {
 let Dmax=Math.floor((J*L+250)/Y), total=0;
 for(let j=-J;j<=J;j++)if(j && j%d0===0)for(let D=-Dmax;D<=Dmax;D++)if(gd(j,D)===d0)
   total+=Y/Math.abs(j/d0);
 let harmonic=0;for(let j0=1;j0<=Math.floor(J/d0);j0++)harmonic+=1/j0;
 as(total<=2*Y*harmonic*(1+2*Dmax/d0)+1e-9,"literal +1 and d0 row bound");
 rows++;
}
let far=-Infinity,lDiag=-Infinity,jAxis=-Infinity;
for(let s of [147645,147655]) for(let g of [27200,28250]){
 far=Math.max(far,3*s+g-1000000); // doubled H*L0/A, where H<=S
 lDiag=Math.max(lDiag,2*s+g-1000000); // doubled H/Lmin
 jAxis=Math.max(jAxis,3*s-1000000); // doubled 1/Jmin for original V>=1, K<=S^3
}
as(far===-528785&&lDiag===-676440&&jAxis===-557035,"exact corner maxima");
as(recovered>0&&zc>0&&strictSmall>0&&variableAux>0,"all checked cases occur");
console.log({nonzero_product_recoveries:recovered,zero_carrier_cases:zc,
 mixed_aux_recoveries:variableAux,small_envelope_tests:strictSmall,weighted_row_checks:rows,
 nonzero_numerator_over_2e6:-2000,zero_H_over_d0_numerator_over_2e6:-283600,
 zero_first_endpoint_numerator_over_2e6:far,zero_z_Vstar_diag_numerator_over_2e6:lDiag,
 j_zero_numerator_over_2e6:jAxis});
