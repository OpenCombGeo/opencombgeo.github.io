#include<bits/stdc++.h>
using namespace std;
using Q=uint64_t;
int pc(int a){return __builtin_popcount(a);}
struct G{
 int n=0,e=0,a[19]={};
 int d(int i)const{return pc(a[i]);}
 G add(int b)const{G g=*this;g.a[n]=b;g.n++;g.e+=pc(b);for(int i=0;i<n;i++)if(b>>i&1)g.a[i]|=1<<n;return g;}
 Q color[19]={};
 Q hash(){
  for(int i=0;i<n;i++)color[i]=d(i)+1;
  Q tmp[19]={};
  for(int l=0;l<3;l++){
   for(int i=0;i<n;i++){Q c=color[i]*23412349ULL; for(int b=a[i];b;b&=b-1){Q z=color[__builtin_ctz(b)];c+=(z+77)*(z+77);}tmp[i]=c;}
   copy(tmp,tmp+n,color);
  }
  Q h=11;for(int i=0;i<n;i++)h+=color[i]*(color[i]+124479);return h;
 }
 bool iso(const G&g,int k=0,int used=0)const{
  if(k==n)return true;
  static int idx[19];
  for(int j=0;j<n;j++)if(!(used>>j&1)&&color[k]==g.color[j]&&d(k)==g.d(j)){
   bool ok=true; for(int i=0;i<k;i++)if(((a[k]>>i)^(g.a[j]>>idx[i]))&1){ok=false;break;}
   if(ok){idx[k]=j;if(iso(g,k+1,used|1<<j))return true;}
  }return false;
 }
};
int R,N,L;long long cnt,pass,base,fails;int F;
int alpha(int b,const G&g){if(!b)return 0;int i=__builtin_ctz(b);b^=1<<i; return max(1+alpha(b&~g.a[i],g),alpha(b,g));}
void check(G &g){
 cnt++;int n=g.n,t=0,total=n,ed[25],z[25];
 auto q=[&](int S){int B=S;for(int b=S;b;b&=b-1)B|=g.a[__builtin_ctz(b)];return R-n+pc(S)+alpha(((1<<n)-1)^B,g);};
 for(int i=0;i<n;i++)for(int b=g.a[i]&((1<<i)-1);b;b&=b-1){int S=ed[t]=(1<<i)|(b&-b);z[t]=q(S);if(z[t]<0)return;total+=z[t++];}
 pass++;if(total+2*(R-3)<=F)return;base++;
 int best[7]={};
 auto group=[&](int fl,int h){
   int S=0,w=0;
   for(int b=fl;b;b&=b-1){int i=__builtin_ctz(b);S|=ed[i];w+=z[i];}
   for(int j=0;j<t;j++)if(!(fl>>j&1)&&(ed[j]&S)==ed[j])return;
   int p=q(S);if(p<h)return;
   best[h]=max(best[h],p+h-w);
 };
 for(int i=0;i<t;i++)for(int j=0;j<i;j++){
   int s=(1<<i)|(1<<j);group(s,1);
   for(int k=0;k<j;k++){int u=s|(1<<k);for(int h=2;h<=R-3;h++)group(u,h);}
 }
 int mx=0;for(int h=1;h<=R-3;h++){for(int k=1;k<h;k++)best[h]=max(best[h],best[h-k]+best[k]);mx=max(mx,best[h]);}
 if(total+mx<=F)return;fails++;if(fails<10){cout<<R<<" "<<N<<" "<<L<<" B="<<total<<" mx="<<mx<<"   ";for(int i=0;i<n;i++)cout<<hex<<g.a[i]<<" ";cout<<dec<<endl;}
}
bool allow(G&g){
 int n=g.n,t=0,total=N+2*(R-3);
 for(int i=0;i<n;i++)for(int b=g.a[i]&((1<<i)-1);b;b&=b-1){int j=__builtin_ctz(b),B=(1<<i)|(1<<j)|g.a[i]|g.a[j];
 int z=R-n+2+alpha(((1<<n)-1)^B,g);if(z<0)return false;total+=z;}
 int extra=R-n+alpha((1<<n)-1,g);
 return extra>=0&&total+extra*(L-g.e)>F;
}
int main(int argc,char**argv){
 if(argc!=4)return 2; R=atoi(argv[1]);N=atoi(argv[2]);L=atoi(argv[3]);if(R<6||R>7||N<3||N>18||L<1||L>24)return 2;F=R==6?36:51;
 vector<G> A(1);for(int k=1;k<=N;k++){
  vector<G>B;unordered_multimap<Q,int> H;
  for(auto &g:A){
   int f=0;for(int i=0;i<k-1;i++)f+=!g.a[i];
   int lo=max(0,(L-g.e)-((N-k)*(2*k+N-k-1))/2),hi=min(k-1,L-g.e);
   if(k==N)lo=max(1,lo);
   for(int d=lo;d<=hi;d++){
    if(L-g.e-d < f-d)continue;
    int mask=0;bool ok=true;
    for(int i=0;i<k-1;i++){if(g.d(i)+1<d){ok=false;break;}if(g.d(i)<d)mask|=1<<i;}
    if(!ok||pc(mask)>d)continue;
    auto next=[](int b){if(!b)return 1<<20;int u=b&-b,v=b+u;return v|(((b^v)/u)>>2);};
    for(int b=(1<<d)-1;b<(1<<(k-1));b=next(b))if((b&mask)==mask){
     G u=g.add(b);
     if(k==N){check(u);continue;}
     if(k>=7&&!allow(u))continue; Q h=u.hash();auto p=H.equal_range(h);bool seen=false;
     for(auto i=p.first;i!=p.second;i++)if(u.iso(B[i->second])){seen=true;break;}
     if(!seen){H.emplace(h,B.size());B.push_back(u);}
    }
   }
  }
  A.swap(B);cerr<<k<<":"<<A.size()<<" ";
 }
 cerr<<"\n"<<R<<" "<<N<<" "<<L<<" cnt "<<cnt<<" pass "<<pass<<" base "<<base<<" fails "<<fails<<endl;return fails?1:0;
}
