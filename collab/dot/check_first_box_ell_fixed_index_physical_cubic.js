// Exact finite CRT/Ramanujan checks and integer exponent ledger for the physical cubic.
function mod(x,p){return (x%p+p)%p}
function gcd(x,y){while(y){[x,y]=[y,x%y]}return Math.abs(x)}
function inv(a,p){for(let x=0;x<p;x++)if(mod(a*x,p)===1%p)return x;throw Error('inverse')}
function mu(n){let a=1;for(let p=2;p*p<=n;p++)if(n%p===0){n/=p;a=-a;if(n%p===0)return 0}return n>1?-a:a}
const exp=(x,p)=>[Math.cos(2*Math.PI*mod(x,p)/p),Math.sin(2*Math.PI*mod(x,p)/p)];
const add=(a,b)=>[a[0]+b[0],a[1]+b[1]];
const scale=(x,a)=>[x*a[0],x*a[1]];
function kl(a,b,v){let out=[0,0];for(let z=0;z<v;z++)if(gcd(z,v)===1)out=add(out,exp(a*z+b*inv(z,v),v));return out}
const nearly=(a,b)=>Math.hypot(a[0]-b[0],a[1]-b[1])<1e-7;
let gauss=0,crt=0,fiber=0;
for(const r of [5,7,11])for(let v=1;v<=36;v++)for(let A=1;A<=15;A++)if(gcd(A,r)===1)
for(let n=-4;n<=5;n++)if(n!==0&&gcd(n,r)===1)for(const k of [-3,-1,1,4]){
 const g=gcd(n*r,v),w=v/g,eps=v%r===0?1:0,gn=g/(r**eps);
 let out=[0,0];
 for(let ee=1;ee<=g;ee++)if(g%ee===0&&gcd(ee,w)===1&&A%(g/ee)===0&&mu(ee)){
   if(ee%(r**eps)||g%ee||gcd(r,w)!==1)throw Error('missing prime reduction');
   out=add(out,scale(mu(ee)*g/ee,kl(A/(g/ee)*inv(ee,w),n*r/g*k,w)));
 }
 if(!nearly(out,kl(A,n*r*k,v)) || gn!==gcd(n,v))throw Error('nonunit decomposition');
 gauss++;
}
for(const w of [1,4,6,9,14,22])for(const q of [2,3,4,5,6,10,14])
for(const r of [11,13,17])for(const L of [5*7*19,7*19*23])if(gcd(r*L,q*w)===1){
 const m=r*L,c=q*w;
 for(const A of [1,2,7])for(const n of [-3,-1,1,2,5])if(gcd(n,w)===1)
 for(const B of [-17,-12,-6,1,8,12,14,32]){
    let out=[0,0];
    for(let t=0;t<c;t++)if(gcd(t,w)===1)
       out=add(out,exp(A*n*r*r*inv(t,w)*q+t*inv(m,c)*B,c));
    const expected=B%q===0?scale(q,kl(A*inv(L,w),n*r*(B/q),w)):[0,0];
    if(!nearly(out,expected))throw Error('cubic CRT');
    crt++;
 }
}
for(let w=1;w<=25;w++)for(let q=1;q<=15;q++)for(let d=1;d<=q;d++)if(q%d===0&&gcd(d,w)===1)
for(const l of [-11,-4,-1,0,1,3,9])for(const A of [-2,0,5]){
 const qp=q/d,c=qp*w;
 let a=[0,0];for(let t=0;t<c;t++)if(gcd(t,w)===1)a=add(a,exp(l*t+qp*A*inv(d*t,w),c));
 const b=l%qp===0?scale(qp,kl(l/qp,A*inv(d,w),w)):[0,0];
 if(!nearly(a,b))throw Error('positive CRT fiber');
 fiber++;
}
let e=Array(8).fill(-1e10),corners=0;
for(const z of [289950,290050])for(const s of [299890,300185])for(const q of [562400,562500]){
 const f=z+s-q,h=z+s+q-1000000;
 const x=[-2*f, -2*f+2*s+2*h-4*z, -2*(z+s), 2*h-6*z,
      3*h-z-s,5*h+s-5*z+270000,s-360000,3*s+2*h-6*z];
 for(let i=0;i<8;i++)e[i]=Math.max(e[i],x[i]);corners++;
}
if(e.join()!=="-54680,-309430,-1179680,-1434430,-132030,-116390,-59815,-533875")throw Error(e);
console.log(gauss,crt,fiber,corners,e);