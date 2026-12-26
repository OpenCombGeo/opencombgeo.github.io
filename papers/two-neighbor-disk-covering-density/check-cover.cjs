function exact(raw,M0){
 const M=BigInt(M0),[u,v,...P]=raw.map(a=>a.map(BigInt));
 const det=(a,b)=>a[0]*b[1]-a[1]*b[0], norm=([a,b])=>a*a+b*b, ab=x=>x<0n?-x:x;
 const area=det(u,v), da=6n*M*M, ans=[];
 if(area<=0||v[1]<=0n||u[1]!==0n)throw Error('invalid lattice');
 if((2n*v[1]-(P.reduce((a,b)=>a>b[1]?a:b[1],P[0][1])-P.reduce((a,b)=>a<b[1]?a:b[1],P[0][1])))<=M)throw Error('far rows');
 if((2n*u[0]-ab(v[0])-(P.reduce((a,b)=>a>b[0]?a:b[0],P[0][0])-P.reduce((a,b)=>a<b[0]?a:b[0],P[0][0])))<=M)throw Error('far columns');
 let internal=0n,external=null,big=0;
 for(let a=0;a<P.length;a++){
  const p=P[a],H=[];
  for(let i=-1;i<=1;i++)for(let j=-1;j<=1;j++)for(let b=0;b<P.length;b++){
   if(!i&&!j&&a===b)continue;
   const d=[P[b][0]+BigInt(i)*u[0]+BigInt(j)*v[0]-p[0],P[b][1]+BigInt(i)*u[1]+BigInt(j)*v[1]-p[1]],z=norm(d);
   if(!z)throw Error('duplicate center');
   H.push([...d,z]);
   if(i===0&&j===0&&Math.floor(a/3)===Math.floor(b/3)){
    if(z>internal)internal=z;if(z>=M*M)throw Error('internal pair not short');
   }else{
    if(external===null||z<external)external=z;if(z<=M*M)throw Error('cross-cluster short edge');
   }
  }
  let n=0,rMax=null;
  for(let i=0;i<H.length;i++)for(let j=i+1;j<H.length;j++){
   const [x,y,s]=H[i],[a,b,t]=H[j];let D=2n*(x*b-y*a);if(!D)continue;
   let X=s*b-y*t,Y=x*t-s*a;if(D<0n){D=-D;X=-X;Y=-Y;}
   if(H.some(([u,v,z])=>2n*(u*X+v*Y)>z*D))continue;
   const N=X*X+Y*Y,DD=M*M*D*D;
   if(N>=DD)throw Error('cover not strict');
   if(!rMax||N*rMax[1]>rMax[0]*DD)rMax=[N,DD];n++;
  }
  if(n<3||!rMax)throw Error('unbounded or empty clipped cell');
  ans.push({n,ratio:Number(rMax[0])/Number(rMax[1])});
 }
 // A/(6M^2) > 1+sqrt(3)/2 is equivalent to A > 3(2+sqrt(3)) M^2.
 const q=area-da;
 if(!(q>0n&&q*q>27n*M**4n))throw Error('density not better than lattice optimum');
 return {area:String(area),density:6*Math.PI*M0*M0/Number(area),internal:Number(internal)/Number(M*M),external:Number(external)/Number(M*M),ans};
}
const raw=[[2558,0],[0,4400],[0,0],[866,499],[866,-499],[160,2200],[-706,1701],[-706,2699]];
console.log(exact(raw,1000));
