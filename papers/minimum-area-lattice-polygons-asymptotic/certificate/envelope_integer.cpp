#include <algorithm>
#include <cassert>
#include <cmath>
#include <cstdint>
#include <iomanip>
#include <iostream>
#include <vector>
#include <gmpxx.h>
using U=uint64_t;
using W=__uint128_t;
using Z=mpz_class;
constexpr U P=U(1)<<48; // square-root bounds scaled by P
constexpr U QSUM=U(1)<<50; // integral upper bounds scaled by QSUM
struct Q{U n,d;};
bool less(Q x,Q y){return W(x.n)*y.d<W(y.n)*x.d;}
bool eq(Q x,Q y){return !less(x,y)&&!less(y,x);}
Z big(W n){return (Z(U(n>>64))<<64)+U(n);}
struct Bound{U lo,hi;};
Bound sqrt_bound(W num,W den){
 assert(num>0&&den>0&&num<=2*den);
 // Float used solely as a starting guess; every returned floor is
 // verified and corrected with exact integer inequalities.
 double approx=double(P)*std::sqrt(double(num)/double(den));
 U m=std::isfinite(approx)&&approx>=0&&approx<=double(2*P)?U(approx):P;
 Z rhs=big(num)*P*P, zden=big(den);
 auto le=[&](U x){return Z(x)*x*zden<=rhs;};
 while(!le(m)) --m;
 while(le(m+1)) ++m;
 assert(le(m)&&!le(m+1)&&m>0);
 return{m,m+1};
}
U ceildiv(Z n,Z d){
 assert(d>0);Z ans=(n+d-1)/d;
 assert(ans<Z(U(1)<<63));return ans.get_ui();
}
int main(){
 constexpr int K=500000;
 std::vector<U> phi(K+1),S(K+1),T(K+1),N(K+1);
 for(int i=1;i<=K;i++)phi[i]=i;
 for(int p=2;p<=K;p++)if(phi[p]==U(p))
   for(int i=p;i<=K;i+=p)phi[i]-=phi[i]/p;
 for(int k=1;k<=K;k++){
  S[k]=S[k-1]+phi[k];T[k]=T[k-1]+U(k)*phi[k];
  N[k]=U(k+1)*S[k]-T[k];
  assert(W(N[k])*k>W(N[k-1])*(k+1));
 }
 assert(S[15]==72&&T[15]==735&&N[15]==417);
 auto val=[&](Q l)->U{
  auto ge=[&](int k){return W(l.n)*N[k]>=W(l.d)*(k+1);};
  assert(ge(K));int lo=1,hi=K;
  while(lo<hi){int m=(lo+hi)/2;if(ge(m))hi=m;else lo=m+1;}
  int b=lo;
  Bound rootlam=sqrt_bound(l.n,l.d),prev{P,P}; U total=0;
  for(int k=1;k<=b;k++){
    U term;
    if(k<b){
      W den=W(l.d)*(k+1);assert(den>W(l.n)*N[k]);
      Bound z=sqrt_bound(den-W(l.n)*N[k],den);
      U sumlo=prev.lo+z.lo,sumhi=prev.hi+z.hi,kp=U(k)*(k+1);
      // sqrt(lambda) T / (k(k+1) (zprev+zcur))
      // times [1/(k+1)+(zprev+2zcur)/(3k(k+1)(zprev+zcur))].
      // Both factors bounded above by using upper numerators,
      // lower denominators; square-root scale P cancels.
      Z numer=Z(rootlam.hi)*T[k]*(Z(3)*k*sumhi+prev.hi+2*z.hi)*QSUM;
      Z dnom=Z(3)*kp*kp*sumlo*sumlo;
      term=ceildiv(numer,dnom);prev=z;
    }else{
      assert(W(l.n)*S[k]>l.d);
      // zprev / sqrt(lambda) times
      // [(lambda S_b-1)/(lambda T_b)+zprev^2/(3 lambda T_b)].
      Z p2=Z(P)*P;
      Z avgnum=Z(3)*p2*big(W(l.n)*S[k]-l.d)+Z(l.d)*prev.hi*prev.hi;
      Z avgden=Z(3)*l.n*T[k]*p2;
      term=ceildiv(Z(prev.hi)*avgnum*QSUM,Z(rootlam.lo)*avgden);
    }
    assert(term<2*QSUM&&total<=2*QSUM-term);total+=term;
  }
  return total;
 };
 Q lower15={16,417},upper15={1,23};
 std::vector<Q> q;for(int e=-34;e<=0;e++)for(int j=0;j<=128;j++)
  q.push_back({U(128+j),U(128)<<(-e)});
 q.push_back(lower15);q.push_back(upper15);
 std::sort(q.begin(),q.end(),less);q.erase(std::unique(q.begin(),q.end(),eq),q.end());
 U mx=0;Q arg{0,1};int tested=0;
 for(auto l:q){
  if(less(lower15,l)&&less(l,upper15))continue;
  U v=val(l);if(v>mx){mx=v;arg=l;}
  assert(W(v)*1000000<W(500150)*QSUM);++tested;
 }
 for(size_t i=1;i<q.size();i++){
  if(less(q[i-1],upper15)&&less(lower15,q[i]))continue;
  assert(W(q[i].n)*q[i-1].d*128<=W(q[i-1].n)*q[i].d*129);
 }
 assert(tested==4462);
 std::cout<<"tested "<<tested<<" endpoints, exact maximal upper numerator "<<mx
          <<" / "<<QSUM<<", lambda "<<arg.n<<"/"<<arg.d<<"\n";
 std::cout<<std::setprecision(17)<<"displayed quotient "<<double(mx)/double(QSUM)<<"\n";
}
