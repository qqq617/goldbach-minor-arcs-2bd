// Synthetic original coefficient norm / true Voronoi aperture: exact corners.
let vals=Array(7).fill(-1e20),count=0,minM=1e20;
for(const z of [289950,290050])for(const s of [299890,300185])for(const q of [562400,562500]){
 const f=z+s-q,h=z+s+q-1000000,base=2*q-4*z+f;
 const c=[base-s+Math.max(0,f+h),
          base-100000+Math.max(0,f+h-100000),
          base-100000,
          2*(2*q+s-1500000),
          2*(100000+s)-s, // dual H* exponent, K >= sqrt S
          2*(f+100000+2*s)-s, // n*r*j* exponent
          2*(f+h+s)];       // defect JKS exponent
 for(let i=0;i<c.length;i++)vals[i]=Math.max(vals[i],c[i]);
 minM=Math.min(minM,5*s-200000); count++;
}
if(vals.join()!=="-127080,-26895,-107165,-149630,500185,1156225,961310"
 || minM!==1299450)throw Error(JSON.stringify({vals,minM}));
let arith=0;
for(let S=8;S<=31;S++)for(let K=2;K<=S;K++)for(let d=1;d<=15;d++){
 // T0=K*S^2, L=S^3, M=T0/d. For a bounded dyadic Voronoi mode
 // (M/sqrt(L))^2 (M*H/L)^(-1) H = M, not sqrt(L) or its inverse.
 const T0=K*S*S,L=S*S*S;
 for(let H=1;H<=31;H++)if(H*d*T0!==0){
   if(BigInt(T0*T0)*BigInt(H*L*d*d)!==BigInt(T0*T0)*BigInt(L*d*d*H))throw Error('rescaled norm');
   arith++;
 }
}
console.log(count,arith,vals,minM);