// Forced-equality game for scout F5. Only "proved" is conclusive.
// Build with c++ -O3 -std=c++17 chords.cpp -o chords
#include <algorithm>
#include <iostream>
#include <vector>
#include <numeric>
using namespace std;
struct Edge { int a,b,p; };
bool crosses(Edge e, Edge f) {
    auto [a,b,p]=e;
    auto [x,y,q]=f;
    return (a<x && x<b && b<y)||(x<a && a<y && y<b);
}
struct Eq {
    vector<int> t;
    Eq(int n):t(n){iota(t.begin(),t.end(),0);}
    int find(int a){while(a!=t[a]) a=t[a]=t[t[a]];return a;}
    bool same(Edge e){return find(e.a)==find(e.b);}
    void add(Edge e){int a=find(e.a), b=find(e.b); t[a]=b;}
};
vector<vector<Edge>> colors;
using Edges=vector<Edge>;
long long nodes=0;
bool force(Eq eq, Edges chosen, int mask) {
    nodes++;
    if (!mask) return true;
    auto compatible=[&](Edge e){
        for(auto f:chosen) if(crosses(e,f)) return false;
        return true;
    };
    auto clash=[&](){
        for(auto e:chosen) if(eq.same(e)) return true;
        for(auto &c:colors) {
            bool varies=false;
            for(auto e:c) if(!eq.same(e)){varies=true;break;}
            if(!varies)return true;
        }
        return false;
    };
    if(!(mask&(mask-1))) {
        for(auto e:colors[__builtin_ctz(mask)]) if(compatible(e)) eq.add(e);
        return clash();
    }
    bool changed=true;
    while(changed) {
        changed=false;
        for(int i=0;i<(int)colors.size();++i) if(mask&(1<<i)) {
            for(auto e:colors[i]) if(!eq.same(e) && compatible(e)) {
                chosen.push_back(e);
                bool fail=force(eq,chosen,mask^(1<<i));
                chosen.pop_back();
                if(fail) {
                    eq.add(e);changed=true;
                    if(clash())return true;
                }
            }
        }
    }
    return false;
}
int main(int argc,char**argv){
    for(int arg=1;arg<argc;arg++){
        int n=stoi(argv[arg]),m=n;
        colors.clear(); nodes=0;
        for(int p=2;p<=m;p++)if(m%p==0){
            while(m%p==0)m/=p;
            Edges c;
            for(int i=0;i<n;++i)for(int j=i+n/p;j<n;j+=n/p)c.push_back({i,j,p});
            colors.push_back(c);
        }
        // Rotate a shortest-step mismatch of the first prime to zero.
        Edge first=colors[0][0];
        bool ok=force(Eq(n),{first},(1<<colors.size())-2);
        cout<<n<<" "<<(ok?"proved":"inconclusive")<<" "<<nodes<<endl;
    }
}
