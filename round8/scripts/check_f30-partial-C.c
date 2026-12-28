// C (hfamily-C.md 4.5): random partial non-crossing matchings with equal/strict labels as stratified certificates in E_30.
// Input: cyclic 30-vectors over digits, one per line.  gcc -O2 -o pm check_f30-partial-C.c && ./pm 3000000 < vectors.txt
// random non-crossing perfect matchings with value-derived equal/strict labels; test infeasibility for p=2,3,5
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#define M 30
int z[M], mi[M], par[M], adjm[M][M], col[M];
int fnd(int x){ while(par[x]!=x) x=par[x]; return x; }
int dfs(int u,int d){ col[u]=1; for(int v=0;v<d;v++) if(adjm[u][v]){ if(col[v]==1) return 1; if(col[v]==0&&dfs(v,d)) return 1;} col[u]=2; return 0; }
int infeas(int d){ for(int c=0;c<d;c++) par[c]=c; int si[15],sj[15],ns=0;
  for(int i=0;i<M;i++){ int j=mi[i]; if(j<=i) continue; /* j<0 free */ int ci=i%d,cj=j%d,off=z[j]-z[i];
    if(off==0){int a=fnd(ci),b=fnd(cj); if(a!=b) par[b]=a;} else { if(off>0){si[ns]=ci;sj[ns]=cj;} else {si[ns]=cj;sj[ns]=ci;} ns++; } }
  memset(adjm,0,sizeof adjm); memset(col,0,sizeof col);
  for(int t=0;t<ns;t++){int a=fnd(si[t]),b=fnd(sj[t]); if(a==b) return 1; adjm[a][b]=1;}
  for(int c=0;c<d;c++) if(!col[c]&&fnd(c)==c&&dfs(c,d)) return 1; return 0; }
void randmatch(){ // random partial non-crossing matching: Motzkin-like walk with free points
  int st[M],sp; int w[M];
  while(1){ int h=0; for(int i=0;i<M;i++){ int r=rand()%3; int u = r==0?1:(r==1?-1:0); if(h==0&&u==-1) u=0; if(h>=M-i&&u==1) u=0; if(h>=M-i) u=-1; w[i]=u; h+=u; } if(h==0) break; }
  int rot=rand()%M; sp=0; for(int i=0;i<M;i++){ int p=(i+rot)%M; mi[p]=-1; if(w[i]==1) st[sp++]=p; else if(w[i]==-1){ int q=st[--sp]; mi[p]=q; mi[q]=p; } } }
int main(int argc,char**argv){ char buf[64]; long T=atol(argv[1]); srand(1); int nv=0, solved=0;
  while(scanf("%63s",buf)==1){ if(strlen(buf)!=M) continue; for(int i=0;i<M;i++) z[i]=buf[i]-'0'; nv++;
    int ok=0; for(long t=0;t<T&&!ok;t++){ randmatch(); if(infeas(15)&&infeas(10)&&infeas(6)) ok=1; }
    if(ok){ solved++; printf("%s :",buf); for(int i=0;i<M;i++) if(mi[i]>i) printf(" %d-%d",i,mi[i]); puts(""); } else printf("%s unsolved\n",buf); }
  printf("vectors %d solved by random matchings %d\n",nv,solved); }
