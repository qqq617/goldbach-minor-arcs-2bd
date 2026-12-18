// CRT mixed primitive Gauss and exact corridor corners.
function gcd(x,y){while(y){[x,y]=[y,x%y]}return Math.abs(x)}
const e=(a,n)=>[Math.cos(2*Math.PI*a/n),Math.sin(2*Math.PI*a/n)];
const m=(a,b)=>[a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]];
function ccy(p,g,k){
 let l=Array(p).fill(-1),x=1;
 for(let i=0;i<p-1;i++){l[x]=i;x=x*g%p}
 return a=>{const b=l[(a%p+p)%p];return b<0?[0,0]:e(b*k,p-1)};
}
function c2(k,power,s){
 let n=2**k,l=Array(n).fill(null),x=1;
 for(let j=0;j<2**(k-2);j++){l[x]=[j,0];l[n-x]=[j,1];x=x*5%n}
 return a=>{const v=l[(a%n+n)%n];return v?m(e(v[0]*power,2**(k-2)),e(v[1]*s,2)):[0,0];}
}
function tau(a,c){let z=[0,0];for(let u=1;u<=a;u++){
 const v=m(c(u),e(u,a));z[0]+=v[0];z[1]+=v[1];
}return z}
const Q=[[1,a=>[1,0]],[3,ccy(3,2,1)],[7,ccy(7,3,3)],
         [4,c2(2,0,1)],[8,c2(3,1,0)],[8,c2(3,1,1)]];
const N=[[5,ccy(5,2,1)],[7,ccy(7,3,1)],[11,ccy(11,2,3)],
         [16,c2(4,1,0)],[16,c2(4,1,1)]];
let crt=0;
for(const [a,c] of Q)for(const [b,d] of N)if(gcd(a,b)===1){
 const l=tau(a*b,x=>m(c(x),d(x))),r=m(m(tau(a,c),tau(b,d)),m(c(b),d(a)));
 const l2=m(l,l),r2=m(m(tau(a,c),tau(a,c)),m(m(tau(b,d),tau(b,d)),m(d(a),d(a))));
 if(Math.hypot(l[0]-r[0],l[1]-r[1])>1e-7 ||
    Math.hypot(l2[0]-r2[0],l2[1]-r2[1])>1e-7)throw Error('CRT Gauss');
 crt++;
}
// Different residues at a retained prime while all other moduli match.
let surviving=0;
for(const Lp of [13,17,19])for(const [b,d] of N)if(gcd(Lp,b)===1){
 const c=Lp===13?ccy(13,2,6):Lp===17?ccy(17,3,8):ccy(19,2,9);
 let t=1; while(c(t)[0]!==-1&&t<Lp)t++;
 if(t===Lp)throw Error('quadratic');
 let h=1;while((h-t)%Lp!==0)h+=8*b;
 const d1=m(d(1),d(1)),dh=m(d(h),d(h));
 if(modUnit(h,b)!==1%(b||1)|| h%8!==1 || Math.hypot(dh[0]-d1[0],dh[1]-d1[1])>1e-8 || c(h)[0]!==-1)
   throw Error('retained conductor');
 surviving++;
}
function modUnit(x,p){return (x%p+p)%p}
let top=-1e9,xc=0;for(const z of [289950,290050])for(const s of [299890,300185])for(const q of [562400,562500]){
 top=Math.max(top, 2*s+q-1000000-2*z+405900);xc++;
}
if(top!==-11130)throw Error('corner');
console.log(crt,surviving,xc,top);