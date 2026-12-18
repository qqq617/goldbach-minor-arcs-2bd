// Ordinary ECMAScript. Sign/scale and quantitative checks for the uncut H splice.
const a=(x,s)=>{if(!x)throw Error(s)};
const near=(x,y)=>Math.abs(x-y)<=1e-11*Math.max(1,Math.abs(x),Math.abs(y));
let tri=0,flags=0,j0=0,patterns=0;
for(let A of [6,12,60,90,210])for(let d=1;d<=A;d++)if(A%d===0)
for(let ell of [d,-d,A,-A])for(let D of [-23,-3,0,9,41])
for(let [X,Y] of [[3,2],[9,5],[17,3],[105,8]]){
 let j=A/ell,n=A/d;
 let left=Math.sqrt(Y),right=Math.sqrt(d/X);
 let Ad=-ell/d*left*right/Math.sqrt(n),Bd=D*left/right/Math.sqrt(n);
 a(near(Ad,-ell*Math.sqrt(Y/X)/Math.sqrt(A))&&near(Bd,D*Math.sqrt(X*Y/A)),"exact d-independent triangular a,b");
 let Q=7*11,P=11*13,K=X*Q,V=Y*P;
 a(near(Math.sqrt(K*V/A)*Math.sqrt(A/(X*Y)),Math.sqrt(Q*P)),"no extra measure in D aperture");tri++;
}
const mod=(x,b)=>((x%b)+b)%b;
for(let b of [5,7,11,13])for(let x=0;x<b;x++)for(let y=0;y<b;y++)if(x||y)for(let c=0;c<b;c++){
 const fixed=mod(x*(y+c*x)-y*x,b)===0;
 a(fixed===(x===0||c===0),"correct e2 exception for lower shear");
 flags++;
}
for(let A of [6,10,12,18,30])for(let C=1;C<=A;C++)if(A%C===0)
for(let k of [-2,-1,1,2])for(let ell=-A;ell<=A;ell++)for(let z=-20;z<=20;z++){
  let D=-A/C,V=C+k*ell,F=z*k*D-V;
  if(F===0||V===0){a(!(!V&&!F&&z!==0),"literal j=0 simultaneous zero");j0++;}
}
let main=-Infinity,empty=-Infinity,triang=-Infinity,tail=-Infinity;
for(let s of [147645,147655])for(let g of [27200,28250]){
  for(let r of [0,1])for(let p of [0,1])for(let t1 of [0,1,2,3])for(let t2 of [0,1,2,3]){
    const passive=(1-r)+(1-p)+[1,0,2,1][t1]+[1,0,2,1][t2];
    if(passive===0)continue;
    const normal=r||p||t1===1||t2===1, exponent= (8-2*passive)*s-1000000 + (normal?0:g+s);
    if(normal)main=Math.max(main,exponent);else empty=Math.max(empty,exponent);
    patterns++;
  }
  triang=Math.max(triang,5*s-g-1000000);
  tail=Math.max(tail,90*s+10*g-10000000+2187500-10937500); // denominator 2e7.
}
a(main===-114070&&empty===-824095&&triang===-288925&&tail===-5178550,"fixed exact norm budgets");
console.log({triangular_identities:tri,shear_stabilizers:flags,j0_zero_cases:j0,marked_and_lower_patterns:patterns,
  principal_over_2e6:main,empty_or_only_flips_over_2e6:empty,triangular_boundary_over_2e6:triang,
  differentiated_far_tail_over_2e7:tail});
