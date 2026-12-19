"use strict";
function mod(a,p){return ((a%p)+p)%p;}
function unit(x,p){return mod(x,p)!==0}
function exp(x){return [Math.cos(2*Math.PI*x),Math.sin(2*Math.PI*x)];}
function mul(a,b){return [a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]];}
function add(a,b){a[0]+=b[0];a[1]+=b[1];}
function scale(a,s){return a.map(x=>x*s)}
function sq(a){return mul(a,a)}
function primitive(p){for(let g=2;g<p;g++){let x=1,n=0;do{x=mod(x*g,p);n++;}while(x!==1);if(n===p-1)return g;}throw Error("Fp generator")}
function logs(g,p){const l=Array(p).fill(-1);let x=1;for(let i=0;i<p-1;i++,x=mod(x*g,p))l[x]=i;return l;}
function glue(a,b,p,q){for(let x=a;x<p*q;x+=p)if(x%q===b)return x;throw Error("crt");}
function close(a,b,t=4e-8){return Math.abs(a[0]-b[0])+Math.abs(a[1]-b[1])<t}
const prime=[3,5,7,11,13,17,19];let principal=0,special=0,supercusps=0,dropRows=0,crtRows=0;
for(const p of prime){
 const g=primitive(p),l=logs(g,p),u=p-1;
 const tau=[];
 for(let j=0;j<u;j++){let z=[0,0];for(let x=1;x<p;x++)add(z,exp(l[x]*j/u+x/p));tau.push(z);}
 for(let eta=1;eta<u;eta++){
  let v=[0,0],selected=[0,0],drops=0;
  for(let chi=0;chi<u;chi++){
    const a=mod(eta+chi,u),b=mod(-eta+chi,u);
    const q=scale(mul(sq(tau[mod(-chi,u)]),mul(tau[a],tau[b])),1/(p*u));
    add(v,q);
    if(chi&&a&&b)add(selected,q);else {drops++;dropRows++;}
  }
  if(!close(v,[-1,0]))throw Error("complete principal");
  const bound=(2*Math.sqrt(p)+1)/(p-1);
  if(Math.hypot(selected[0]+1,selected[1])>bound+1e-9||drops>3)throw Error("formal dropping types");
  principal++;if(eta===u/2)special++;
 }
 let D=2;while(l[D]%2===0)D++;
 const q=p*p, du=q-1;
 function fm(a,b){const ax=a%p,ay=Math.floor(a/p),bx=b%p,by=Math.floor(b/p);return mod(ax*bx+D*ay*by,p)+p*mod(ax*by+ay*bx,p);}
 let gp=null;
 for(let a=2;a<q;a++){let z=1,n=0;do{z=fm(z,a);n++;}while(z!==1);if(n===du){gp=a;break;}}
 if(gp===null)throw Error("Fp2 generator");
 const L=Array(q).fill(-1);let z=1;for(let j=0;j<du;j++,z=fm(z,gp))L[z]=j;
 for(let a=0;a<du;a+=u){
  if(mod(a*p-a,du)===0)continue;
  let v=[0,0],selected=[0,0];
  for(let chi=0;chi<u;chi++){
   let gg=[0,0];
   for(let z=1;z<q;z++){
      const x=z%p,y=Math.floor(z/p),n=mod(x*x-D*y*y,p);
      if(!unit(n,p))throw Error("norm zero");
      add(gg,exp(L[z]*a/du+l[n]*chi/u+2*x/p));
   }
   const value=scale(mul(sq(tau[mod(-chi,u)]),gg),-1/(p*u));
   add(v,value); if(chi)add(selected,value);
  }
  if(!close(v,[-1,0]))throw Error("complete depth-zero");
  if(Math.hypot(selected[0]+1,selected[1])>1/(p-1)+1e-9)throw Error("omitted trivial");
  supercusps++;
 }
}
for(const [p,q] of [[3,5],[3,7],[5,7],[7,11]]){
 const lp=logs(primitive(p),p),lq=logs(primitive(q),q);
 for(let a=1;a<p-1;a++)for(let b=1;b<q-1;b++){
  let t=[0,0],tp=[0,0],tq=[0,0];
  for(let x=1;x<p;x++){
    add(tp,exp(-a*lp[x]/(p-1)+x/p));
    for(let y=1;y<q;y++)add(t,exp(-a*lp[x]/(p-1)-b*lq[y]/(q-1)+glue(x,y,p,q)/(p*q)));
  }
  for(let y=1;y<q;y++)add(tq,exp(-b*lq[y]/(q-1)+y/q));
  const unram=exp(2*(a*lp[q%p]/(p-1)+b*lq[p%q]/(q-1)));
  if(!close(mul(sq(t),unram),mul(sq(tp),sq(tq))))throw Error("composite cross unit");
  crtRows++;
 }
}
const den=4000000,raw=15320,mat=raw+218750+2000+14800-2*147645;
const full=5*147655+3*40000-1000000+8550+14800;
if(mat!==-44420||full!==-118375)throw Error("budget "+mat+" "+full);
const result={principal,special,supercusps,dropRows,crtRows,den,pooledError:mat,directHigh:full};
if(typeof text==="function")text(result);else console.log(result);
