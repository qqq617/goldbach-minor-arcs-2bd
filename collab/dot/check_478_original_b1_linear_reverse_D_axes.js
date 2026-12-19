// Raised-level exact native axis ledger for all old dilation and primitive exponent profiles.
const pps=x=>Math.max(0,x), vals={};
function put(key,score,data){if(!vals[key]||vals[key].score<score) vals[key]={score,...data};}
const role=["r","p","t1","t2"];
const options=[{k:"L",mL:[0],mR:[]},{k:"L",mL:[1],mR:[]},{k:"L",mL:[2],mR:[]},{k:"L",mL:[3],mR:[]},{k:"R",mL:[],mR:[2]},{k:"R",mL:[],mR:[3]},{k:"Z",mL:[],mR:[2,3]},{k:"O",mL:[],mR:[]}];
let cards=0;
for(const S of [147645,147655])for(const G of [27200,28250])for(const x of [0,1])for(const y of [0,1]){
 const e=[1+x,1,1+y,1];
 for(const {k,mL,mR} of options){
   function loop(i,B,J,K,lA,rA,lC,lB,rB,vol){
    if(i===4){
      if(k==="O"&&vol===0)return;
      const o=B.filter(j=>j===0).length;
      const q=B.reduce((a,b)=>a+b,0)*S,L=G+(2-lA)*S,R=(3-rA)*S;
      const src2=(k==="Z"?6:7)*S-1000000+2*109375;
      const local2=(-2*vol-lC-lB-rB+K.reduce((a,b)=>a+b,0)-(k==="R"?1:0))*S;
      const res=q===0&&k==="O"?0:pps(G+5*S-2*q-(lA+rA)*S);
      const score=(src2+local2+pps(L-q)+pps(R-q))*32+7*res;
      put(k==="O"?"O"+o:k,score,{S,G,e,B,J,K,lA,rA,lC,lB,rB,vol,res});cards++;return;
    }
    const ml=mL.includes(i),mr=mR.includes(i),unitL=k==="O",unitR=!mr;
    for(let b=0;b<=e[i];b++){
      if(b===2&&(ml||mr))continue;
      for(let j=0;j<=(unitL?0:e[i]-b);j++)for(let u=0;u<=(unitR?0:e[i]-b);u++){
         const lb=(ml&&b===1&&j===0)?1:0,rb=(mr&&b===1&&u===0)?1:0;
         loop(i+1,[...B,b],[...J,j],[...K,u],lA+j+lb,rA+u+rb,lC+Math.max(j,Number(ml))-j,lB+lb,rB+rb,vol+e[i]-b);
      }
    }
   }
   loop(0,[],[],[],0,0,0,0,0,0);
 }
}
const expected={L:-1375200,R:-1375200,Z:-4555445,O1:-1375200,O2:-3964825,O3:-1897655,O4:-5196160,O0:-1375200};
for(const [k,v] of Object.entries(expected))if(vals[k].score!==v)throw Error(k+" actual "+vals[k].score+" expected "+v+" "+JSON.stringify(vals[k]));
if(typeof text==="function")text({cards,den:64000000,vals});else console.log(JSON.stringify({cards,den:64000000,vals}));