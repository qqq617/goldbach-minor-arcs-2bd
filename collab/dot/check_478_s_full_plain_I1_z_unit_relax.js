// Node / ECMAScript. Finite integer audit of the fully active artificial holes.
const A1=(x,s)=>{if(!x)throw Error(s)};
const gcd=(x,y)=>y?gcd(y,x%y):Math.abs(x);
let c=[0,0,0,0,0];
for(let [r,p,t1,t2] of [[5,7,11,13],[7,11,13,5],[13,11,7,5],[11,5,13,7]]) {
  for(let C= t1; C<=40*t1; C+=t1)
  for(let k of [-4,-3,-2,-1,1,2,3,4])
  for(let j=-11;j<=11;j++) for(let l=-11;l<=11;l++) {
   const V=C+k*l;
   if(V%t2)continue;
   for(let D=-3;D<=3;D++){
    const A=j*l-C*D;if(A<=0 || gcd(A,r*p*t1*t2*k)!==1)continue;
    for(let z of Array.from({length:2*(Math.min(r*t2,p*t1,r*p)-1)+1},(_,i)=>i-(Math.min(r*t2,p*t1,r*p)-1))) {
      if(z===0||z%r&&z%p)continue;
      const U=j*z-C,F=z*(j+k*D)-V;
      if(U%r||F%p)continue;
      A1(C*F===U*V-z*k*A,"first signed identity");
      A1((j+k*D)*(l-D*z)===A-D*F,"second signed identity");
      A1(j!==0&&l!==0&&V!==0,"universal nonzero");
      A1(z%r!==0||z%p!==0,"intersection outside true cap");
      if(z%r===0){A1(C%r===0&&F!==0,"r first then p");c[0]++;if(D===0)c[2]++;if(C%p===0)c[4]++;}
      if(z%p===0){A1(V%p===0&&U!==0&&C%p!==0,"p first then r");c[1]++;if(D===0)c[3]++;}
    }
   }
  }
}
A1(c.every(x=>x>0),"each branch and first-zero endpoint witnessed");
let max=-Infinity;
for(let s of [147645,147655]) for(let g of [27200,28250]) max=Math.max(max,-1000000+s+g);
A1(max===-824095,"doubled first-zero ratio numerator");
console.log({r_hole:c[0],p_hole:c[1],r_first_zero:c[2],p_first_zero:c[3],r_extra_s:c[4],
  doubled_first_zero_exponent_over_1e6:max});
