const U=[2558n,0n],V=[0n,4400n],M=1000n;
const A=[0n,0n],B=[866n,499n],C=[866n,-499n],D=[160n,2200n],E=[-706n,1701n];
const add=(a,b)=>a.map((x,i)=>x+b[i]),sub=(a,b)=>a.map((x,i)=>x-b[i]);
const turn=a=>sub([160n,2200n],a), refl=([x,y])=>[x,-y], a1=add(A,U),e1=add(E,U);
const low=[[A,B,C],[B,C,a1]], gap=[[A,B,E],[B,D,E],[B,D,e1],[a1,B,e1]];
const faces=[...low,...low.map(t=>t.map(turn)),...gap,...gap.map(t=>t.map(refl))];
const sq=a=>a[0]*a[0]+a[1]*a[1], det=(a,b)=>a[0]*b[1]-a[1]*b[0], mod=(x,m)=>(x%m+m)%m;
const ledger=new Map(), types=new Map();
let sum=0n;
for(let [x,y,z] of faces){
 let delta=det(sub(y,x),sub(z,x));
 if(delta===0n)throw Error('degenerate');
 if(delta<0n){[y,z]=[z,y];delta=-delta;}
 sum+=delta;
 const product=sq(sub(y,x))*sq(sub(z,y))*sq(sub(x,z));
 if(product>=4n*delta*delta*M*M)throw Error('non-strict cover');
 types.set(String(delta),(types.get(String(delta))??0)+1);
 for(const [a,b] of [[x,y],[y,z],[z,x]]){
  const [dx,dy]=sub(b,a);
  const k=[mod(a[0],U[0]),mod(a[1],V[1]),dx,dy].join(',');
  const l=[mod(b[0],U[0]),mod(b[1],V[1]),-dx,-dy].join(',');
  if(ledger.has(l)){const left=ledger.get(l)-1;if(left)ledger.set(l,left);else ledger.delete(l);}
  else ledger.set(k,(ledger.get(k)??0)+1);
 }
}
if(ledger.size||sum!==2n*det(U,V))throw Error('not a periodic dissection');
console.log({faces:faces.length,doubledArea:String(sum),types:Object.fromEntries(types)});
