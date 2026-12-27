// OpenCombGeo ten-piece disk: rational interval checks, Node.js, no dependencies.
// Intervals are pairs of BigInts in units of 10^-24.
const S=10n**24n;
const floor=(x,y)=>{if(y<0n)return floor(-x,-y);if(x<0n)return -((-x+y-1n)/y);return x/y};
const ceil=(x,y)=>-floor(-x,y);
const frac=(x,y=1n)=>[floor(BigInt(x)*S,BigInt(y)),ceil(BigInt(x)*S,BigInt(y))];
const add=([a,b],[c,d])=>[a+c,b+d], neg=([a,b])=>[-b,-a], sub=(a,b)=>add(a,neg(b));
const min=a=>a.reduce((x,y)=>x<y?x:y),max=a=>a.reduce((x,y)=>x>y?x:y);
const mul=([a,b],[c,d])=>{const t=[a*c,a*d,b*c,b*d];return [floor(min(t),S),ceil(max(t),S)]};
const div=([a,b],[c,d])=>{if(c*d<=0n)throw Error('division across zero');const p=[[a,c],[a,d],[b,c],[b,d]];return [min(p.map(([x,y])=>floor(x*S,y))),max(p.map(([x,y])=>ceil(x*S,y)))]};
const abs=x=>max([x[1],-x[0]]);
const sqrtFloor=n=>{if(n<0n)throw Error('negative root');if(n<2n)return n;let a=n,b=(a+1n)/2n;while(b<a){a=b;b=(a+n/a)/2n}return a};
const root=([a,b])=>[sqrtFloor(a*S),sqrtFloor(b*S)+1n];
const sq=a=>mul(a,a);
const check=(pass,label)=>{if(!pass)throw Error(label)};
const atanInv=k=>{let s=frac(0),j=0n;for(;j<25n;j++)s=add(s,frac(j%2n===0n?1n:-1n,(2n*j+1n)*k**(2n*j+1n)));return [s[0]-frac(1n,(2n*j+1n)*k**(2n*j+1n))[1],s[1]]};
const pi=sub(mul(frac(16),atanInv(5n)),mul(frac(4),atanInv(239n)));
const fact=n=>{let a=1n;for(let i=2n;i<=n;i++)a*=i;return a};
function trig(x,odd){
  let p=frac(1n,fact(40n+odd));
  const x2=sq(x);
  for(let j=19n;j>=0n;j--)p=add(mul(p,x2),frac(j%2n===0n?1n:-1n,fact(2n*j+odd)));
  if(odd)p=mul(p,x);
  // Taylor's theorem: |remainder| <= |x|^(41+odd)/(41+odd)!.
  const n=41n+odd,err=ceil(abs(x)**n,fact(n)*S**(n-1n));
  return [p[0]-err,p[1]+err];
}
const sin=x=>trig(x,1n),cos=x=>trig(x,0n);
const alpha=mul(frac(2,9),pi),s=sin(mul(frac(2),alpha)),p=cos(mul(frac(2),alpha));
const k=div(frac(1),mul(frac(2),s));
const A=sub(frac(1),sq(k)),B=mul(k,cos(alpha));
const d=div(sub(root(add(sq(B),A)),B),mul(frac(2),A));
check(d[0]>frac(37476221418n,10n**11n)[1] && d[1]<frac(37476221419n,10n**11n)[0],"d enclosure");
const a=[frac(76828056706n,10n**11n)[0],frac(76828056709n,10n**11n)[1]];
check(sin(div([a[0],a[0]],frac(2)))[1]<d[0] && d[1]<sin(div([a[1],a[1]],frac(2)))[0],"a enclosure");
const delta=sub(a,alpha), bm=sub(alpha,mul(frac(7,2),delta)), bp=a;
check(delta[0]>0n && sin(div(alpha,frac(2)))[1]<d[0],"construction outer chords");
check(mul(k,d)[1]<div(cos(alpha),frac(2))[0],"construction uses the smaller root");
check(mul(frac(8),a)[1]<mul(frac(2),pi)[0],"nine traces needed");
check(sub(a,mul(frac(9),delta))[0]>0n,"gaps and sums of adjacent gaps");
check(bm[0]>0n && bp[1]<div(pi,frac(2))[0],"angles");
const c=sub(frac(1,4),sq(d));
const R=b=>{const h=cos(b);return div(sub(h,root(sub(sq(h),mul(frac(4),c)))),frac(2))};
const rm=R(bm),r0=R(alpha),rp=R(bp);
const rprime=div(sin(alpha),sub(div(c,sq(r0)),frac(1)));
const gap=sub(bm,alpha);
const tangent=div(sub(sub(rm,r0),mul(rprime,gap)),sq(gap));
const secant=div(sub(rp,r0),sub(bp,alpha));
check(tangent[0]>frac(546040,1000000)[1],"strict lower tangent quadratic");
check(secant[1]<frac(411052,1000000)[0],"secant bound");
check(rp[1]<frac(219107,1000000)[0],"max radius");
for(let j=1;j<=4;j++){
  const u=mul(frac(j,9),pi);
  const sinN=[0,4,1,-3,-2][j],cosN=[0,2,4,-3,-1][j];
  const sn=mul(frac(Math.sign(sinN)),sin(mul(frac(Math.abs(sinN),9),pi)));
  const cs=mul(frac(Math.sign(cosN)),cos(mul(frac(Math.abs(cosN),9),pi)));
  const factor=div(mul(sn,cs),mul(sin(u),cos(u)));
  check(abs(factor)<frac(354,100)[0],"Fourier bound at mode "+j);
}
const coef=sub(sub(s,mul(p,mul(frac(42,100),frac(354,100)))),mul(frac(220,4000),sq(frac(354,100))));
check(coef[0]>frac(37,1000)[1],"positive averaging coefficient");
const output=[];
for(const [label,x] of [["d",d],["minimum tangent quotient",tangent],["max secant",secant],["max root",rp],["coefficient",coef]])output.push(label+": enclosure approx ["+x.map(t=>(Number(t)/Number(S)).toFixed(10)).join(", ")+"]");

for (const line of output) console.log(line);

