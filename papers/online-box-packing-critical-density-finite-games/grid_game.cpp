// Exact bounded grid game. The time limit can return UNKNOWN, never LOSS.
#include <algorithm>
#include <array>
#include <chrono>
#include <cmath>
#include <cstdint>
#include <iostream>
#include <unordered_map>
#include <unordered_set>
#include <vector>
using U=__uint128_t;
struct Hash { size_t operator()(U x)const {uint64_t a=(uint64_t)x,b=(uint64_t)(x>>64);return a^(b*0x9e3779b97f4a7c15ULL+(a<<6)+(a>>2));}};
int M,Q,limit;long long calls;std::vector<U> place[12];std::vector<std::array<std::array<U,256>,8>> chunks;int wins[12]={0,1};std::unordered_map<U,bool,Hash> memo;std::chrono::steady_clock::time_point start;U corners;
int pop(U a){return __builtin_popcountll((uint64_t)a)+__builtin_popcountll((uint64_t)(a>>64));}
int isqrt(int r){int s=0;while((s+1)*(s+1)<=r)++s;return s;}
bool clear(U m,int k){if(k==0)return true;if(k>M)return false;for(U z:place[k])if(!(m&z))return true;return false;}
U canon(U m){std::array<U,8> v{};for(auto &a:chunks){int t=(int)(m&255);m>>=8;if(t)for(int j=0;j<8;++j)v[j]|=a[j][t];if(!m)break;}return *std::min_element(v.begin(),v.end());}
bool W(U m){auto it=memo.find(m);if(it!=memo.end())return it->second;++calls;if(calls%10000==0 && std::chrono::duration_cast<std::chrono::milliseconds>(std::chrono::steady_clock::now()-start).count()>1000LL*limit)throw 1;
 int r=Q-pop(m);if(r<4)return true;for(int k=1;k<M;++k)if(wins[k]>=r&&clear(m,k)){memo[m]=true;return true;}
 for(int s=isqrt(r);s>=1;--s){if(s>M){memo[m]=false;return false;}std::unordered_set<U,Hash> seen;std::vector<std::pair<int,U>> cand;int k2=isqrt(r-s*s);for(U z:place[s])if(!(m&z)){U b=canon(m|z);if(seen.insert(b).second){int score=16*clear(b,k2)+pop(b&corners);cand.push_back({score,b});}}std::sort(cand.rbegin(),cand.rend());bool ok=false;for(auto b:cand)if(W(b.second)){ok=true;break;}if(!ok){memo[m]=false;return false;}}
 memo[m]=true;return true;}
void prepare(){for(auto &p:place)p.clear();for(int s=1;s<=M;++s)for(int y=0;y+s<=M;++y)for(int x=0;x+s<=M;++x){U z=0;for(int yy=y;yy<y+s;++yy)z|=((U(1)<<s)-1)<<(yy*M+x);place[s].push_back(z);}corners=(U(1)<<0)|(U(1)<<(M-1))|(U(1)<<(M*(M-1)))|(U(1)<<(M*M-1));chunks.clear();for(int base=0;base<M*M;base+=8){std::array<std::array<U,256>,8> a{};for(int j=0;j<8;++j)for(int t=1;t<256;++t){int i=base+__builtin_ctz(t),b=t&-t;U bit=0;if(i<M*M){int x=i%M,y=i/M;if(j/4)x=M-1-x;for(int k=0;k<j%4;++k){int ox=x;x=M-1-y;y=ox;}bit=U(1)<<(M*y+x);}a[j][t]=a[j][t-b]|bit;}chunks.push_back(a);}}
int main(int argc,char**argv){int maxM=argc>1?atoi(argv[1]):9;limit=argc>2?atoi(argv[2]):20;if(maxM<2||maxM>11||limit<1)return 2;for(M=2;M<=maxM;++M){Q=((M+1)*(M+1)-1)/2;Q=std::min(Q,M*M);prepare();memo.clear();calls=0;start=std::chrono::steady_clock::now();try{bool win=W(0);std::cout<<M<<" "<<Q<<" "<<(win?"WIN":"LOSS")<<" "<<calls<<std::endl;if(win)wins[M]=Q;else break;}catch(int){std::cout<<M<<" "<<Q<<" UNKNOWN "<<calls<<std::endl;break;}}}
