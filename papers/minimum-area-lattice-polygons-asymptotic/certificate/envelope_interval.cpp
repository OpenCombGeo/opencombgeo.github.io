#include <algorithm>
#include <cassert>
#include <cfenv>
#include <cmath>
#include <cstring>
#include <cstdint>
#include <iostream>
#include <iomanip>
#include <limits>
#include <vector>
using U=uint64_t;
using W=__uint128_t;
struct Q { U n,d; };
bool less(Q x,Q y){return W(x.n)*y.d<W(y.n)*x.d;}
bool eq(Q x,Q y){return !less(x,y)&&!less(y,x);}

// Outward-rounded positive IEEE binary64 intervals. All intermediate
// operations have positive finite values normal in binary64.
double outward(double x,bool upper) {
 assert(x>0 && std::isfinite(x));
 U bits;std::memcpy(&bits,&x,sizeof bits);
 bits=upper?bits+1:bits-1;std::memcpy(&x,&bits,sizeof bits);
 return x;
}
struct Interval { double lo,hi; };
Interval exact_int(W n){ assert(n>0); double v=double(n);return{outward(v,false),outward(v,true)}; }
Interval add(Interval a,Interval b){return{outward(a.lo+b.lo,false),outward(a.hi+b.hi,true)};}
Interval mul(Interval a,Interval b){return{outward(a.lo*b.lo,false),outward(a.hi*b.hi,true)};}
Interval div(Interval a,Interval b){return{outward(a.lo/b.hi,false),outward(a.hi/b.lo,true)};}
Interval sqr(Interval a){return mul(a,a);}
Interval root(Interval a){return{outward(std::sqrt(a.lo),false),outward(std::sqrt(a.hi),true)};}
Interval div128(W x,W y){return div(exact_int(x),exact_int(y));}

int main(){
 static_assert(std::numeric_limits<double>::is_iec559);
 static_assert(std::numeric_limits<double>::digits==53);
 assert(std::fesetround(FE_TONEAREST)==0);
 constexpr int K=500000;
 std::vector<U> phi(K+1), S(K+1), T(K+1), N(K+1);
 for(int i=1;i<=K;i++)phi[i]=i;
 for(int p=2;p<=K;p++)if(phi[p]==U(p))
   for(int i=p;i<=K;i+=p)phi[i]-=phi[i]/p;
 for(int k=1;k<=K;k++){
   S[k]=S[k-1]+phi[k];T[k]=T[k-1]+U(k)*phi[k];
   N[k]=U(k+1)*S[k]-T[k];
   assert(W(N[k])*k>W(N[k-1])*(k+1));
 }
 assert(S[15]==72 && T[15]==735 && N[15]==417);
 auto val=[&](Q l)->Interval{
  // b minimal index with lambda D_b >= 1, all decisions exact.
  auto ge=[&](int k){return W(l.n)*N[k]>=W(l.d)*(k+1);};
  assert(ge(K)); int lo=1, hi=K;
  while(lo<hi){int m=(lo+hi)/2;if(ge(m))hi=m;else lo=m+1;}
  int b=lo;
  Interval one{1.,1.},two{2.,2.},three{3.,3.}; Interval lam=div128(l.n,l.d), t=div(one,root(lam)), prev=one, ans{0.,0.};
  for(int k=1;k<=b;k++){
    if(k<b){
      W den=W(l.d)*(k+1), num=den-W(l.n)*N[k];
      assert(num>0);
      Interval z=root(div128(num,den));
      Interval kp=exact_int(W(k)*(k+1)), sum=add(prev,z), dz=div(mul(lam,exact_int(T[k])),mul(kp,sum));
      // integral of g(t^2(1-z^2)) over this layer, no subtraction.
      Interval av=add(div(one,exact_int(k+1)),div(add(prev,mul(two,z)),mul(mul(three,kp),sum)));
      ans=add(ans,mul(mul(t,dz),av));
      prev=z;
    }else{
      W num=W(l.n)*S[k]-l.d; // positive exactly; terminal average of g
      assert(W(l.n)*S[k]>l.d);
      Interval base=div128(num,W(l.n)*T[k]);
      Interval av=add(base,div(sqr(prev),mul(mul(three,lam),exact_int(T[k]))));
      ans=add(ans,mul(mul(t,prev),av));
    }
  }
  assert(std::isfinite(ans.hi)&&ans.lo>0.0&&ans.hi>=ans.lo);
  return ans;
 };
 Q lower15={16,417},upper15={1,23};
 std::vector<Q> q;for(int e=-34;e<=0;e++)for(int j=0;j<=128;j++)
   q.push_back({U(128+j),U(128)<<(-e)});
 q.push_back(lower15);q.push_back(upper15);
 std::sort(q.begin(),q.end(),less);
 q.erase(std::unique(q.begin(),q.end(),eq),q.end());
 double mx=0;Q arg{0,1};int tested=0;
 for(auto l:q){
   if(less(lower15,l)&&less(l,upper15))continue;
   Interval v=val(l);if(v.hi>mx){mx=v.hi;arg=l;}
   // The tested bound is strictly below 500150/10^6; the interval for that rational
   // supplies a safe lower comparator.
   assert(v.hi<div128(500150,1000000).lo);
   ++tested;
 }
 // Check the retained grid intervals outside (lower15,upper15) have ratio <=129/128.
 for(size_t i=1;i<q.size();i++){
    if(less(q[i-1],upper15)&&less(lower15,q[i]))continue;
    assert(W(q[i].n)*q[i-1].d*128<=W(q[i-1].n)*q[i].d*129);
 }
 std::cout<<std::setprecision(17)<<"test count "<<tested<<" maximum rigorous upper "<<mx
          <<" at lambda "<<arg.n<<"/"<<arg.d<<"\n";
}
