
"use strict";
// Exact certificate for the thirteen-piece diameter of the radius-1/2 disk.
// All tests use BigInt. The trigonometric tests are for lower-bound inequalities;
// the upper-bound construction itself uses only arithmetic and square roots.
function check(ok,msg){if(!ok)throw Error(msg);}
const S=10n**30n, I=(l,h=l)=>[l,h];
function floor(a,b){if(b<0n){a=-a;b=-b;}return a>=0n?a/b:-((-a+b-1n)/b);}
const ceil=(a,b)=>-floor(-a,b);
const iq=(a,b=1n)=>I(floor(BigInt(a)*S,BigInt(b)),ceil(BigInt(a)*S,BigInt(b)));
const d=(str)=>{const neg=str.startsWith("-");if(neg)str=str.slice(1);const [a,b=""]=str.split(".");return iq(BigInt((neg?"-":"")+a+b),10n**BigInt(b.length));};
const add=(a,b)=>I(a[0]+b[0],a[1]+b[1]), minus=(a)=>I(-a[1],-a[0]), sub=(a,b)=>add(a,minus(b));
const low=a=>a.reduce((x,y)=>x<y?x:y), high=a=>a.reduce((x,y)=>x>y?x:y);
const m=(a,b)=>{const c=a.flatMap(x=>b.map(y=>x*y));return I(floor(low(c),S),ceil(high(c),S));};
const div=(a,b)=>{check(b[0]>0n || b[1]<0n,"division interval");const lo=a.flatMap(x=>b.map(y=>floor(x*S,y))),hi=a.flatMap(x=>b.map(y=>ceil(x*S,y)));return I(low(lo),high(hi));};
const sq=a=>m(a,a), sc=(a,k,l=1)=>m(a,iq(k,l));
function isqrt(x){check(x>=0n,"negative square root");let lo=0n,hi=1n;while(hi*hi<=x)hi*=2n;while(hi-lo>1n){const p=(hi+lo)/2n;if(p*p<=x)lo=p;else hi=p;}return lo;}
const root=a=>I(isqrt(a[0]*S),isqrt(a[1]*S)+1n);
const gt=(a,b)=>a[0]>b[1], lt=(a,b)=>a[1]<b[0];
// Optional independent check of the one numerical constant used here.
// Machin's formula and alternating arctan sums bound pi far more tightly
// than the interval needed by the proof.

function atanInv(n){
 let y=iq(0),j=1,power=BigInt(n);
 for(let k=0;k<32;k++,j+=2,power*=BigInt(n*n)){
   let a=iq(1n,BigInt(j)*power);y=k%2?sub(y,a):add(y,a);
 }
 const a=iq(1n,BigInt(j)*power);
 return I(y[0],y[1]+a[1]);
}
const pi=sub(sc(atanInv(5),16),sc(atanInv(239),4));
// Alternating sums through term 12; enclose the remainder in term 13.
function trig(x,odd){
 check(x[0]>=0n&&x[1]<=d("2.06")[1],"Taylor range");
 let a=odd?x:iq(1),y=iq(0),j=odd?1:0;
 for(let k=0;k<=12;k++,j+=2){y=k%2?sub(y,a):add(y,a);a=sc(m(a,sq(x)),1,(j+1)*(j+2));}
 return I(y[0]-a[1],y[1]);
}
const sn=x=>trig(x,true),co=x=>trig(x,false);
const p=(a,x)=>a.reduceRight((s,k)=>add(m(s,x),iq(k)),iq(0));
const f=x=>p([1,-13,40,-32],x);
const t=I(d(".1121531188629198")[0],d(".1121531188629201")[1]);
check(gt(f(I(t[0])),iq(0))&&lt(f(I(t[1])),iq(0)),"root isolated");
check(lt(add(iq(-13),sc(I(t[1]),80)),iq(0)),"f strictly decreasing on the bracket");
const cap=root(t),Alo=d(".6829"),Ahi=d(".683"),zer=iq(0),half=d(".5");
check(lt(sn(sc(Alo,1,2)),cap)&&gt(sn(sc(Ahi,1,2)),cap),"angular enclosure");
const A=I(Alo[0],Ahi[1]);
const R=b=>sc(sub(co(b),root(sub(sc(t,4),sq(sn(b))))),1,2);
check(gt(sub(sc(pi,1,2),sc(A,3,2)),d(".5462")),"step-three mean b");
check(gt(div(sn(d(".5462")),root(sub(sc(t,4),sq(sn(d(".5462")))))),d("1.22")),"step-three derivative R'/R");
check(lt(div(co(d(".717")),sn(d(".717"))),d("1.16")),"step-three lower endpoint cotangent");
check(gt(sc(sub(sc(pi,2),sc(A,5)),1,4),d(".717")),"step-three minimum sine argument");
check(gt(sn(sc(A,3)),d(".887")),"long gaps");
check(gt(R(d(".477")),d(".200"))&&gt(R(d(".523")),d(".209"))&&gt(R(d(".5462")),d(".215"))&&gt(R(d(".5829")),d(".226")),"forced-tip radius estimates");
check(gt(sc(pi,1,6),d(".523")),"step-six mean radius");
const smallR=d(".16744636");
check(gt(sc(smallR,2),cap),"inner circle diameter");
check(gt(div(sub(add(iq(1,4),sq(smallR)),t),smallR),co(d(".137"))),"small arc");
check(lt(sub(add(sc(A,10),d(".274")),sc(pi,2)),d(".821")),"non-small deficit");
check(gt(sub(A,d(".20525")),d(".477")),"non-small mean b");
check(gt(sn(d(".95528")),d(".81"))&&gt(sn(d("1.05528")),d(".86")),"step-four sine comparisons");
check(gt(sc(sub(sc(A,4),d(".821")),1,2),d(".95528")),"step-four, small deficit");
check(gt(sc(sub(sc(A,4),d(".621")),1,2),d("1.05528")),"step-four, large deficit");
let fours=0;
for(let a=0;a<10;a++)for(let b=a+1;b<10;b++)for(let c=b+1;c<10;c++)for(let d=c+1;d<10;d++){
 const v=[a,b,c,d];check(v.some((x,i)=>v.slice(i+1).some(y=>[3,4,6,7].includes(y-x))),"four tips");fours++;
}
// Exact polynomial identities in Q[t]/(1-13t+40t^2-32t^3).
// qa and qm are exact rationals, not interval operations.
function gcd(a,b){if(a<0n)a=-a;while(b)[a,b]=[b,a%b];return a;}
function rational(a,b=1n){a=BigInt(a);b=BigInt(b);const g=gcd(a,b);return [a/g,b/g];}
const qa=([a,b],[c,d])=>rational(a*d+b*c,b*d),qn=([a,b])=>[-a,b],qm=([a,b],[c,d])=>rational(a*c,b*d);
const C=(...a)=>[0,1,2].map(i=>Array.isArray(a[i])?rational(...a[i]):rational(a[i]??0));
const pa=(a,b)=>a.map((x,i)=>qa(x,b[i])),pn=a=>a.map(qn),ps=(a,b)=>pa(a,pn(b));
function pm(a,b){const v=Array.from({length:5},()=>rational(0));for(let i=0;i<3;i++)for(let j=0;j<3;j++)v[i+j]=qa(v[i+j],qm(a[i],b[j]));
for(let i=4;i>=3;i--)for(let j=0;j<3;j++)v[i-3+j]=qa(v[i-3+j],qm(v[i],rational([1,-13,40][j],32)));return v.slice(0,3);}
const p0=a=>a.every(x=>x[0]===0n);
const same=(a,b,msg)=>check(p0(ps(a,b)),msg);
const pnorm=([x,y])=>pa(pm(x,x),pm(y,y));
const TT=C(0,1),UU=C(1,-7,8),cc=C(1,-2), q=C([1,2],-2);
same(pm(UU,UU),C(0,1,-1),"sin A half square");
const Jx=C(0,[1,2]),Jy=C([1,2],[-5,2],4);
const Kx=C(-1,[17,2],-8),Ky=C([-1,2],[7,2],-4);
const Px=C(0,[3,2]),Py=C([-1,2],[9,2],-4);
same(pm(q,ps(pm(C(2),pm(cc,cc)),C(1))),Jx,"J x");
same(pm(C(4),pm(q,pm(UU,cc))),Jy,"J y");
same(pm(C(2),pm(cc,Kx)),pn(pm(TT,powerPoly([7,-56,112,-64]))),"K x");
same(pm(C(2),pm(cc,Ky)),pm(UU,powerPoly([1,-24,80,-64])),"K y");
function powerPoly(v){return v.reduceRight((s,k)=>pa(pm(s,TT),C(k)),C(0));}
const dx=ps(Jx,Kx),dy=ps(Jy,Ky);
same(pnorm([dx,dy]),C(0,2),"Q3-Q7 squared");
same(pm(C(2),Px),pa(pa(Jx,Kx),dy),"square center x");
same(pm(C(2),Py),ps(pa(Jy,Ky),dx),"square center y");
same(pnorm([ps(Px,C([1,2])),Py]),TT,"P0 to B1 squared");
// R(pi/2-3A/2)=sqrt(t)/(2 cos A) satisfies its quadratic.
// Multiplication by 4 cos(A)^2 is exactly the defining cubic.
const cA=p([1,-2],t),sinA=sc(p([1,-7,8],t),2);
const bSin=m(cap,p([3,-4],t)); // cos(pi/2-3A/2)=sin(3A/2)
const r0=div(cap,sc(cA,2));
check(lt(r0,sc(bSin,1,2)),"smaller root");
// Rational interval replay for all remaining strict upper-bound comparisons.
const pair=(x,y)=>[x,y], plus=(a,b)=>a.map((x,i)=>add(x,b[i])), dif=(a,b)=>a.map((x,i)=>sub(x,b[i]));
const times=([x,y],[u,v])=>[sub(m(x,u),m(y,v)),add(m(x,v),m(y,u))], conj=([x,y])=>[x,minus(y)];
const det=([x,y],[u,v])=>sub(m(x,v),m(y,u));
const dot=([x,y],[u,v])=>add(m(x,u),m(y,v));
const multiple=(a,s)=>a.map(x=>m(x,s)), n2=a=>dot(a,a);
function power(x,k){let u=[iq(1),zer];while(k-->0)u=times(u,x);return u;}
const rot=[cA,sinA], P=[sc(t,3,2),zer];P[1]=sc(add(add(iq(-1),sc(t,9)),sc(sq(t),-8)),1,2);
const W=multiple(conj(times(P,P)),div(iq(1),n2(P)));
const L=multiple(conj(power(rot,3)),iq(-1));
const X=times(L,conj(W));
for(const w of [W,X])check(gt(w[0],zer)&&gt(w[1],zer)&&gt(det(w,rot),zer),"0<w,L-w<A");
check(gt(P[0],zer)&&lt(P[1],zer),"P ray lies between the two reflected boundary rays");
const B=[multiple(conj(W),half)];
for(const z of [W,rot,rot,rot,rot,rot,W,X,rot])B.push(times(B.at(-1),z));
const wI=i=>B[(10+i)%10];
const F=power(rot,5);
const fix=(a,b)=>{
 const mid=multiple(plus(a,b),half), u=n2(mid);
 return multiple(mid,sub(iq(1),root(div(sub(add(t,u),iq(1,4)),u))));
};
const V=[];
for(let i=0;i<10;i++)V.push(fix(wI(i-1),wI(i+1)), i===0?P : i===6?times(F,conj(P)):fix(wI(i),wI(i+1)));
const at=i=>V[(20+i)%20],O=[zer,zer];
let count=0,max=0n;
function sd(a,b,msg){const u=n2(dif(a,b));check(lt(u,t),msg);if(u[1]>max)max=u[1];count++;}
const centralEqual=new Set(["1,6","8,13","14,20","13,20","14,21"]);
for(let i=0;i<10;i++){
 const a=wI(i),b=wI(i+1),q=at(2*i),u=at(2*i+1),r=at(2*i+2),prev=at(2*i-1);
 check(gt(det(a,u),zer)&&gt(det(u,b),zer)&&gt(dot(a,u),zer)&&gt(dot(u,b),zer),"P in boundary angular interval");
 check(gt(det(prev,q),zer)&&gt(det(q,u),zer)&&gt(dot(prev,q),zer)&&gt(dot(q,u),zer),"Q inside midpoint sector");
 check(lt(det(dif(q,prev),dif(a,q)),zer)&&lt(det(dif(u,q),dif(a,q)),zer),"connector outward from both adjacent inner edges");
 for(const v of [q,u,r]){check(lt(n2(v),iq(1,4))&&gt(n2(v),zer),"interior vertices");check(gt(dot(a,v),zer)&&gt(dot(b,v),zer),"acute arc-to-vertex directions");}
 sd(q,u,"outer inner-vertex pair");sd(q,r,"outer inner-vertex pair");sd(u,r,"outer inner-vertex pair");
 // The far endpoint distances and both midpoint-to-endpoint distances
 // follow by construction. The nearer endpoint distances also follow
 // analytically, but strict slack is checked here.
 sd(a,q,"near endpoint");sd(b,r,"near endpoint");
}
for(const [f,g] of [[1,7],[7,13],[13,21]]){
 for(let i=f;i<=g;i++){
  sd(at(i),O,"center distance");
  for(let j=i+1;j<=g;j++)if(!centralEqual.has(i+","+j))sd(at(i),at(j),"strict central pair "+[i,j]);
 }
}
function decimal(n){return Number(n)/Number(S);}
console.log(JSON.stringify({fourSubsetsChecked:fours,strictDistanceChecks:count,maxStrictSquaredUpper:decimal(max),exactCentralPairs:centralEqual.size,t:[decimal(t[0]),decimal(t[1])],d:[decimal(cap[0]),decimal(cap[1])]}));


// CONTINUUM EXTENSION. Parameters are cos(x), cos(y) in [cos(w), cos(pi-4A)].
// The critical equalities at P_0 and P_6 remain exactly the five just proved.
const rightCos=minus(power(rot,4)[0]); // cos(pi-4A) = -cos(4A)
check(gt(rightCos,W[0])&&lt(rightCos,iq(1))&&gt(W[0],zer),"cosine interval");
check(gt(W[0],cA)&&gt(cA,zer),"w < A < pi/2");
check(lt(W[0],div(P[0],root(n2(P)))),"cos w < cos(w/2)");
check(lt(rightCos,div(P[0],root(n2(P)))),"w/2 < pi-4A");
const WRange=I(W[0][0],rightCos[1]);
const krot=n=>power(rot,n);
const halfv=v=>multiple(v,half);
let boxes=0, deepest=0, extCount=0, maxExt=0n;
function ext(a,b,depth){
 function unit(h){return [h,root(sub(iq(1),sq(h)))];}
 let xx=unit(a),yy=unit(b);
 const B=[halfv(conj(xx))];
 for(let i=0;i<6;i++)B.push(halfv(krot(i)));
 B.push(halfv(times(F,yy)),halfv(times(F,L)),halfv(conj(L)));
 const wI=i=>B[(10+i)%10];
 const V=[];
 for(let i=0;i<10;i++)V.push(fix(wI(i-1),wI(i+1)), i===0?P : i===6?times(F,conj(P)):fix(wI(i),wI(i+1)));
 const at=i=>V[(20+i)%20],O=[zer,zer];let n=0,top=0n;
 function sd(a,b,msg){const u=n2(dif(a,b));check(lt(u,t),msg);if(u[1]>top)top=u[1];n++;}
 for(let i=0;i<10;i++){
  const a=wI(i),b=wI(i+1),q=at(2*i),u=at(2*i+1),r=at(2*i+2),prev=at(2*i-1);
  check(gt(det(a,u),zer)&&gt(det(u,b),zer)&&gt(dot(a,u),zer)&&gt(dot(u,b),zer),"P in boundary angular interval");
  check(gt(det(prev,q),zer)&&gt(det(q,u),zer)&&gt(dot(prev,q),zer)&&gt(dot(q,u),zer),"Q inside midpoint sector");
  check(lt(det(dif(q,prev),dif(a,q)),zer)&&lt(det(dif(u,q),dif(a,q)),zer),"connector outward from both adjacent inner edges");
  for(const v of [q,u,r]){check(lt(n2(v),iq(1,4))&&gt(n2(v),zer),"interior vertices");check(gt(dot(a,v),zer)&&gt(dot(b,v),zer),"acute arc-to-vertex directions");}
  sd(q,u,"outer inner-vertex pair "+i);sd(q,r,"outer inner-vertex pair "+i);sd(u,r,"outer inner-vertex pair "+i);
  sd(a,q,"near endpoint");sd(b,r,"near endpoint");
 }
 for(const [f,g] of [[1,7],[7,13],[13,21]]){
  for(let i=f;i<=g;i++){
   sd(at(i),O,"center distance");
   for(let j=i+1;j<=g;j++)if(!centralEqual.has(i+","+j))sd(at(i),at(j),"strict central pair "+[i,j]);
  }
 }
 check(n===146,"unexpected strict count");
 boxes++;deepest=Math.max(deepest,depth);extCount+=n;if(top>maxExt)maxExt=top;
}
function split(a,b,depth=0){
 try{ext(a,b,depth);return;}catch(e){
  if(depth>25)throw e;
  if((a[1]-a[0])>(b[1]-b[0])){const m=(a[0]+a[1])/2n;split(I(a[0],m),b,depth+1);split(I(m,a[1]),b,depth+1);}
  else{const m=(b[0]+b[1])/2n;split(a,I(b[0],m),depth+1);split(a,I(m,b[1]),depth+1);}
 }
}
split(WRange,WRange);
console.log(JSON.stringify({boxes,deepest,extCount,maxExt:decimal(maxExt)}));

// Forced interface P: strict separation and inward/outward derivative witnesses.
const ua=[iq(1),iq(-1)],ub=[iq(-1),iq(-1)],uc=[iq(-1),iq(5)];
const J0=at(6),K0=at(14),Q4=at(8),B1=wI(1);
function pos(p,v){check(gt(dot(dif(P,p),v),zer),"directional derivative");}
check(gt(n2(dif(P,Q4)),t),"P too far from Q4");
pos(J0,ua);pos(K0,ua);
pos(B1,ub);pos(J0,ub);
pos(B1,uc);pos(K0,uc);
check(gt(sn(sc(A,3)),cA),"long gap step four and five");
console.log("forced-interface signs checked");

