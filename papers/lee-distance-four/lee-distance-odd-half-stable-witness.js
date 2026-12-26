/* Exact verification of the stable Lee-distance witness. Standard Node.js; no libraries.
 * Run: node lee-distance-odd-half-stable-witness.js
 * All arithmetic is on the listed small integers, including exact floors/ceilings of /3.
 * The search has no timeout, randomness, early success assumption, or call limit.
 */

// Enumerate ordered (x,a) in A_3^2, taking both nearest-integer choices.
const V=[];
for(let p=-3;p<=3;p++)for(let q=-3;q<=3;q++)for(let r=-3;r<=3;r++){
 const x=[p,q,r,-p-q-r];if(Math.abs(x[3])>3)continue;
 const L=x.map(t=>Math.floor(2*t/3)),H=x.map(t=>Math.ceil(2*t/3));
 for(let b=L[0];b<=H[0];b++)for(let c=L[1];c<=H[1];c++)for(let d=L[2];d<=H[2];d++){
  const e=-b-c-d;if(L[3]<=e&&e<=H[3])V.push([x,[b,c,d,e]]);
 }
}
const A=V.map(()=>[]);let edgeCount=0;
for(let i=0;i<V.length;i++)for(let j=i+1;j<V.length;j++){
 const [x,a]=V[i],[y,b]=V[j];
 let dx=0,da=0,match=false;
 for(let h=0;h<4;h++){
  const d=x[h]-y[h],e=a[h]-b[h];dx=Math.max(dx,Math.abs(d));da=Math.max(da,Math.abs(e));
  if(d*e===6)match=true;
 }
 if(dx===3 && da<=2 && match){edgeCount++;A[i].push(j);A[j].push(i);}
}
const K=[];
for(let t=0;t<3;t++)for(const c of [-3,3]){
 const y=[-1,0,0];y[t]+=c;
 const[p,q,r]=y,x=[(p+q+r)/2,(p-q-r)/2,(-p+q-r)/2,(-p-q+r)/2];
 const a=x.map(s=>Math.round(2*s/3));
 const i=V.findIndex(([z,b])=>x.every((v,k)=>v===z[k]&&a[k]===b[k]));
 if(i<0)throw Error('missing clique');
 K.push(i);
}
if(K.length!==6||!K.every(i=>K.every(j=>i===j||A[i].includes(j))))throw Error('not a clique');
if(V.length!==643||edgeCount!==30810)throw Error('unexpected graph');

// Exact, exhaustive 7-color decision. By permuting names fix the six clique colors.
// For an uncolored vertex F is its used-neighbor color bitset and D is its uncolored degree.
// Select maximum saturation, then maximum uncolored degree, then earliest vertex.
// Try every allowable color in ascending order, tracking changed masks for exact undo.
const n=V.length,P=new Uint8Array(128),D=new Uint16Array(n),F=new Uint8Array(n),C=new Uint8Array(n);
for(let i=1;i<128;i++)P[i]=P[i>>1]+(i&1);
for(let s=0;s<K.length;s++){const i=K[s];C[i]=1<<s;for(const j of A[i])F[j]|=1<<s;}
for(let i=0;i<n;i++)D[i]=A[i].filter(j=>!C[j]).length;
let calls=0,fails=0;
const H=Array.from({length:n},()=>new Uint16Array(n));
function color(depth){
 calls++;
 if(depth===n-K.length)return true;
 let w=-1,m=-1,d=-1;
 for(let i=0;i<n;i++)if(!C[i]){
  const p=P[F[i]],q=D[i];
  if(p===7){fails++;return false;}
  if(p>m||p===m&&q>d){w=i;m=p;d=q;}
 }
 const W=A[w],T=H[depth];
 for(const j of W)if(!C[j])D[j]--;
 let b=127^F[w];
 while(b){
  const c=b&-b;b^=c;C[w]=c;let len=0;
  for(const j of W)if(!C[j]&&!(F[j]&c)){F[j]|=c;T[len++]=j;}
  const got=color(depth+1);
  if(got)return true;
  for(let m=0;m<len;m++)F[T[m]]^=c;
 }
 C[w]=0;
 for(const j of W)if(!C[j])D[j]++;
 return false;
}
const answer=color(0);
if(answer || calls!==160890 || fails!==14211) throw Error('unexpected search result or traversal');
console.log({vertices:V.length,edges:edgeCount,clique:K,colorable:answer,calls,fails});
