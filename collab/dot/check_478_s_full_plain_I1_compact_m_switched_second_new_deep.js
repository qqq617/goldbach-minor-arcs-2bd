// Rigid exponent check with theta = 7/64 and actual old/continuous
// bracket radius N^2/A (no variance from the fourth moment's weight).
const D=1e6,den=128*D;
const ns=[147645,147655],gs=[27200,28250];
const values=[];
for(const s of ns)for(const g of gs){
 const regular=b=>448*s-64*D+7*D-128*b;
 const Y0=8*s-D;
 const exc=b=>regular(b)+7*Math.max(0,4*b-Y0);
 const holo=b=>448*s-64*D-64*g-256*b;
 if(Y0<=0)throw Error("unavailable exceptional radius");
 for(const b of [74000,81000,2000]){
   if(exc(b+1)>=exc(b))throw Error("must decrease beyond cut");
 }
 values.push([regular(74000),exc(81000),holo(2000)]);
}
const maxima=[0,1,2].map(j=>Math.max(...values.map(x=>x[j])));
if(maxima[0]!==-322560||maxima[1]!==-219240||maxima[2]!==-103360)
  throw Error("wrong exact box maximum: "+maxima);
console.log({corners:values.length,maxima,denominator:den,decimal:maxima.map(x=>x/den)});
