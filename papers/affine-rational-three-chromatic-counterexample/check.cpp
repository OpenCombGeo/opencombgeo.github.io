#include <bits/stdc++.h>
using namespace std;
using ll=long long;
struct Orb{int a,b,z,w;};
struct Pt{int i,j,k; bool operator<(const Pt&b)const{return tie(i,j,k)<tie(b.i,b.j,b.k);} bool operator==(const Pt&b)const{return i==b.i&&j==b.j&&k==b.k;}};
int fold(int x,int m){x=(x%m+m)%m;return min(x,m-x);}
int main(){
 ifstream f("data.txt");int M,C,W,R,P,N,L;if(!(f>>M>>C>>W>>R>>P>>N>>L)||M!=16384||C!=16384||W!=1000000||R!=240||P!=83||N!=39||L!=4)return 2;
 vector<int>T(M);for(int&v:T)if(!(f>>v)||v<-C||v>C)return 2;
 vector<Orb> O(N);int zmax=0;ll sw=0;
 for(auto &o:O){if(!(f>>o.a>>o.b>>o.z>>o.w))return 2;if(o.a<0||o.a>o.b||o.b>R||o.z<0||o.z>R||o.w<0||o.w>W||o.a*o.a+o.b*o.b+P*o.z*o.z!=R*R)return 2;zmax=max(zmax,o.z);sw+=o.w;}
 if(sw!=W||!f)return 3;
 // Independently enumerate the required shell, including zero-weight orbits.
 vector<tuple<int,int,int>> shell;
 for(int z=0;P*z*z<=R*R;z++)
   for(int a=0;2*a*a<=R*R-P*z*z;a++)
     for(int b=a;a*a+b*b+P*z*z<=R*R;b++)
       if(a*a+b*b+P*z*z==R*R)shell.emplace_back(a,b,z);
 if(shell.size()!=O.size())return 3;
 for(int i=0;i<N;i++)if(shell[i]!=make_tuple(O[i].a,O[i].b,O[i].z))return 3;
 // Read and validate ALL levels before the first pruning test.
 const ll expected[4]={-1584636773793792000LL,-2037621605793792000LL,-2150867813793792000LL,-2179179365793792000LL};
 array<int,4> ms,zs; array<ll,4> bounds;
 for(int l=0;l<L;l++){
   if(!(f>>ms[l]>>zs[l]>>bounds[l])||ms[l]!=(2048<<l)||zs[l]!=ms[l]/8||bounds[l]!=expected[l])return 4;
 }
 f>>ws;if(!f.eof())return 4;
 vector<Pt> bad;ll den=2LL*W*C*C*C;
 for(int l=0;l<L;l++){
 int m=ms[l],mz=zs[l];ll bound=bounds[l];
 vector<vector<int>>A(m/2+1,vector<int>(N)),B=A,Z(mz/2+1,vector<int>(zmax+1));
 for(int i=0;i<=m/2;i++)for(int t=0;t<N;t++){A[i][t]=T[(ll)i*O[t].a*(M/m)%M];B[i][t]=T[(ll)i*O[t].b*(M/m)%M];}
 for(int k=0;k<=mz/2;k++)for(int z=0;z<=zmax;z++)Z[k][z]=T[(ll)k*z*(M/mz)%M];
 vector<ll> G(zmax+1);ll minval=LLONG_MAX,tests=0;Pt minpt{};vector<Pt> next;
 auto makeG=[&](int i,int j){fill(G.begin(),G.end(),0);for(int t=0;t<N;t++){const auto&o=O[t];G[o.z]+=(ll)o.w*((ll)A[i][t]*B[j][t]+(ll)B[i][t]*A[j][t]);}};
 auto test=[&](int i,int j,int k){ll v=0;for(int z=0;z<=zmax;z++)v+=G[z]*(ll)Z[k][z];tests++;if(v<minval){minval=v;minpt={i,j,k};}if(v<bound)next.push_back({i,j,k});};
 if(l==0){
 for(int i=0;i<=m/2;i++)for(int j=i;j<=m/2;j++){makeG(i,j);for(int k=0;k<=mz/2;k++)test(i,j,k);}
 }else{
 vector<Pt> cand;
 for(auto t:bad)for(int a=-1;a<=1;a++)for(int b=-1;b<=1;b++)for(int c=-1;c<=1;c++){
 int i=fold(2*t.i+a,m),j=fold(2*t.j+b,m),k=fold(2*t.k+c,mz);if(i>j)swap(i,j);cand.push_back({i,j,k});}
 sort(cand.begin(),cand.end());cand.erase(unique(cand.begin(),cand.end()),cand.end());
 int ii=-1,jj=-1;for(auto t:cand){if(ii!=t.i||jj!=t.j){ii=t.i;jj=t.j;makeG(ii,jj);}test(t.i,t.j,t.k);}
 }
 cout<<"level "<<l<<" m="<<m<<" mz="<<mz<<" tests="<<tests<<" survivors="<<next.size()<<" min="<<setprecision(12)<<(double)minval/(double)den<<" at "<<minpt.i<<","<<minpt.j<<","<<minpt.k<<" raw="<<minval<<" bound="<<bound<<endl;
 // The complete counts are mathematical outputs, not numerical guesses.
 bad.swap(next);
 if(bad.empty()){cout<<"PASS"<<endl;return 0;}
 }

 cout<<"UNRESOLVED "<<bad.size()<<endl;return 1;
}
