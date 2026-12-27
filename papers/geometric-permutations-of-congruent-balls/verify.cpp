// Exhaustive interval exclusion for two geometric permutations of four unit balls.
// C++17 with signed and unsigned 128-bit integers (GCC or Clang). No floating point.
// Optional first and last sign labels, inclusive (0..255), for split independent replay.
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <limits>
#include <stdexcept>
using std::array; using std::min; using std::max;
using Z=std::int64_t; using W=__int128_t; using U=__uint128_t;
constexpr Z S=Z(1)<<32;
static Z checked(W x){if(x<std::numeric_limits<Z>::min() || x>std::numeric_limits<Z>::max()) throw std::overflow_error("interval overflow");return Z(x);}
// Signed floor/ceil (the denominator must be positive).
static Z floorq(W n,W d){if(d<=0) throw std::logic_error("nonpositive divisor");return checked(n/d-(n%d<0));}
static Z ceilq(W n,W d){if(d<=0) throw std::logic_error("nonpositive divisor");return checked(n/d+(n%d>0));}
// Integer Newton iteration starts above sqrt(n) and stops at its floor.
static Z floorroot(U n){if(!n)return 0;std::uint64_t hi=std::uint64_t(n>>64),lo=std::uint64_t(n);int bits=hi?128-__builtin_clzll(hi):64-__builtin_clzll(lo);U x=U(1)<<((bits+1)/2);for(;;){U y=(x+n/x)/2;if(y>=x)return checked(W(x));x=y;}}
static Z ceilroot(U n){Z a=floorroot(n);return a+(U(a)*a!=n);}
struct I{Z l,h;I(int n=0):l(Z(n)*S),h(l){} I(Z a,Z b):l(a),h(b){if(a>b)throw std::logic_error("reversed interval");} Z width()const{return h-l;}};
static I operator+(I a,I b){return {checked(W(a.l)+b.l),checked(W(a.h)+b.h)};}
static I operator-(I a,I b){return {checked(W(a.l)-b.h),checked(W(a.h)-b.l)};}
static I operator-(I a){return {checked(-W(a.h)),checked(-W(a.l))};}
static I operator*(I a,I b){W x=W(a.l)*b.l,y=W(a.l)*b.h,z=W(a.h)*b.l,w=W(a.h)*b.h;return {floorq(min(min(x,y),min(z,w)),S),ceilq(max(max(x,y),max(z,w)),S)};}
static I operator/(I a,I b){if(b.l<=0)throw std::logic_error("divisor crosses zero");return {floorq(W(a.l)*S,a.l<0?b.l:b.h),ceilq(W(a.h)*S,a.h>0?b.l:b.h)};}
static I sq(I x){W a=W(x.l)*x.l,b=W(x.h)*x.h;return {floorq(x.l>0||x.h<0?min(a,b):0,S),ceilq(max(a,b),S)};}
static I rt(I x){if(x.h<0)throw std::logic_error("negative radicand");return {floorroot(U(max(Z(0),x.l))*S),ceilroot(U(x.h)*S)};}
// Signed 2 sqrt(x(1-x)); extrema at endpoints and, for the maximum, x=1/2.
static I arc(I x,int sign){Z l=max(Z(0),x.l),h=min(S,x.h);if(l>h)throw std::logic_error("invalid angle interval");U a=U(4)*l*(S-l),b=U(4)*h*(S-h);I r(floorroot(min(a,b)),(2*l<=S&&2*h>=S)?S:ceilroot(max(a,b)));return sign>0?r:-r;}
using Box=array<I,6>;
const int O[2][4]={{0,1,2,3},{0,2,3,1}},pos2[4]={0,3,1,2};
// For each opposite-sign pair the sign of sin(wj-wi) switches precisely when
// sin^2(wi/2)+sin^2(wj/2) crosses 1. Sign zeros/undecided pairs are retained.
static bool pin(const I*a,const int*sg,const int*o){int idx[4]={o[1],o[0],o[3],o[2]},neg[4]={1,-1,-1,1};int state=3;for(int i=0;i<4;i++)for(int j=i+1;j<4;j++){int m=idx[i],n=idx[j],s=0;if(sg[m]==sg[n]){I v=sg[m]*(a[n]-a[m]);if(v.l>0)s=1;if(v.h<0)s=-1;}else{I ss=a[m]+a[n];if(ss.h<S)s=sg[n];if(ss.l>S)s=-sg[n];}if(s){s*=neg[i]*neg[j];state&=s>0?1:2;if(!state)return false;}}return true;}
struct Count{std::uint64_t nodes=0,leaves[4]={}, maxdepth=0;void add(const Count&b){nodes+=b.nodes;for(int i=0;i<4;i++)leaves[i]+=b.leaves[i];maxdepth=max(maxdepth,b.maxdepth);}};
// Exact elimination of c/d in the signed quadrant chart 216. An uncertain or
// ill-conditioned coefficient never yields a rejection; ordinary splitting continues.
static bool radial(const I* u,const I*v,const I*cu,I d,I si,const int*su,const int*sv){I R[4],L[4],Zc[4];for(int i=0;i<4;i++){R[i]=su[i]*u[i];L[i]=sv[i]*v[i];Zc[i]=cu[i]-d;}int low[4]={0,3,0,3},hi[4]={1,2,2,1};I p[4],g[4];for(int e=0;e<4;e++){int l=low[e],h=hi[e];I H=R[l]+R[h],J=L[l]+L[h],D=Zc[h]-Zc[l];if(min(H.l,J.l)<S/4)return false;if(e>=2)std::swap(H,J);I den=si*rt(1+sq(D/J));p[e]=(D/H)/den;g[e]=J/den;if(p[e].l<=-31*S/32||p[e].h>=31*S/32||g[e].l<=0)return false;}
 I cap=4*p[3]/g[3];if(cap.h<0)return true;
 I lhs=2*((1-p[0])/(1+p[0])+(1-p[1])/(1+p[1])+(1+p[2])/(1-p[2])+(1-p[3])/(1+p[3]));
 I rhs=g[0]/(1+p[0])+g[1]/(1+p[1])+g[2]/(1-p[2])-g[3]/(1+p[3]);
 return W(lhs.l)*S > W(max(Z(0),rhs.h))*max(Z(0),cap.h);}
// Return zero for undecided. 1 = pin orientation, 2 = radial, 3 = pair or triple.
static int rule(const Box&z,int lab,const int*su,const int*sv){I c=z[0],d=z[1],kk=1-d,si=rt(1-sq(c));I a[4],b[4],u[4],v[4],cu[4],cv[4];for(int i=0;i<4;i++){a[i]=kk*z[i+2];b[i]=kk*(1-z[i+2]);}if(!pin(b,sv,O[0])||!pin(a,su,O[1]))return 1;for(int i=0;i<4;i++){u[i]=arc(a[i],su[i]);v[i]=arc(b[i],sv[i]);cu[i]=1-2*a[i];cv[i]=1-2*b[i];}if(lab==216&&radial(u,v,cu,d,si,su,sv))return 2;
 static const I root2=rt(I(2));I triple=si*root2;
 for(int i=0;i<4;i++)for(int j=i+1;j<4;j++){I du=u[j]-u[i],dv=v[j]-v[i],g=du+c*dv,q=c*du+dv;
  if(g.h<(si*rt(sq(v[i]+v[j])+sq(cv[i]+cv[j]))).l)return 3;
  Z h=pos2[i]<pos2[j]?q.h:-q.l;
  if(h<(si*rt(sq(u[i]+u[j])+sq(cu[i]+cu[j]))).l)return 3;
  if(j-i>=2 && (g.h<triple.l || g.h<(si*rt(sq(dv)+sq(cv[i]-cv[j]))).l))return 3;
  if(std::abs(pos2[j]-pos2[i])>=2 && (h<triple.l || h<(si*rt(sq(du)+sq(cu[i]-cu[j]))).l))return 3;
 }return 0;}
static void walk(Box&z,int lab,const int*su,const int*sv,int depth,Count&k){++k.nodes;k.maxdepth=max(k.maxdepth,(std::uint64_t)depth);int stop=rule(z,lab,su,sv);if(stop){k.leaves[stop]++;return;}
 int which=0;Z best=0;const int weight[6]={10,13,16,16,16,16};for(int i=0;i<6;i++)if(z[i].width()*weight[i]>best){best=z[i].width()*weight[i];which=i;}
 Z l=z[which].l,h=z[which].h,m=l+(h-l)/2;if(m==l||m==h||depth>120)throw std::runtime_error("unverified box: insufficient resolution");z[which].h=m;walk(z,lab,su,sv,depth+1,k);z[which].h=h;z[which].l=m;walk(z,lab,su,sv,depth+1,k);z[which].l=l;}
int main(int argc,char**argv){int first=argc>1?std::atoi(argv[1]):0,last=argc>2?std::atoi(argv[2]):255;if(first<0||last>255||first>last)return 2;Count all;for(int lab=first;lab<=last;lab++){int su[4],sv[4];int w=lab;for(int i=0;i<4;i++){su[i]=w&1?1:-1;sv[i]=w&2?1:-1;w>>=2;}Box z={I(0,ceilroot(U(S)*S/2)),I(0,S/2),I(0,S),I(0,S),I(0,S),I(0,S)};Count k;walk(z,lab,su,sv,0,k);all.add(k);std::cout<<lab<<' '<<k.nodes<<' '<<k.leaves[1]<<' '<<k.leaves[2]<<' '<<k.leaves[3]<<' '<<k.maxdepth<<'\n';}std::cout<<"EXCLUDED "<<first<<' '<<last<<" nodes "<<all.nodes<<" pin "<<all.leaves[1]<<" radial "<<all.leaves[2]<<" pair "<<all.leaves[3]<<" depth "<<all.maxdepth<<'\n';}
