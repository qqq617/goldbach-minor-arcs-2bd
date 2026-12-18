// Actual nonsquare numerator, normalization after gcd tags, and relative corner.
function gcd(a,b){while(b){[a,b]=[b,a%b]}return a<0n?-a:a}
function square(a){
 if(a<0n)return false;let lo=0n,hi=1n;while(hi*hi<a)hi*=2n;
 while(lo<hi){let k=(lo+hi)/2n;if(k*k<a)lo=k+1n;else hi=k}
 return lo*lo===a
}
let qr=0n, weights=0n;
for(const L of [15n,35n,105n,385n])for(let A=1n;A<=42n;A++)if(gcd(A,L)===1n)
for(let Y=1n;Y<=45n;Y++)for(const sign of [-1n,1n])if(gcd(Y,L)===1n)
for(let g0=1n;g0<=A;g0++)if(A%g0===0n)
for(let g1=1n;g1<=Y;g1++)if(Y%g1===0n){
  const g=gcd(g0,g1), a=g0/g,b=g1/g,D=g*a*b;
  const N=-sign*L*(A/g0)*(Y/g1)*a*b;
  if(N*g*g!==-sign*L*A*Y || square(N))throw Error('nonsquare');
  if(D!==g1*a)throw Error('normalization');
  qr++;
  for(let a1=1n;a1<=g1;a1++)if(g1%a1===0n){
     let d1=g1/a1;
     // (sqrt(D)/(a b d1 sqrt(a1)))^2 <= (1/(sqrt(a)b))^2.
     if(D*a*b*b>a*a*b*b*d1*d1*a1)throw Error('gcd weight');
     weights++;
  }
}
let exponent=-1e9,corners=0;for(const z of [289950,290050])for(const sigma of [299890,300185])for(const q of [562400,562500]){
  // (sigma+h)/2 - (3/2)z with h=z+sigma+q-1.
  exponent=Math.max(exponent,2*sigma+q-1000000-2*z);corners++;
}
if(exponent!==-417030)throw Error('corner');
console.log(Number(qr),Number(weights),corners,exponent);