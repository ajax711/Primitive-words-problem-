/* check for r2q-D.md: exhaustive mode. usage: m SEGLEN ; gcc -O2 */
/* Random/exhaustive test: generalized nested two-partner patterns on R_m tuples, m with two primes.
   covered if lengthvec not in union V_p, or exists S, alpha (type p1), beta (type p2), p1!=p2, alpha+beta<=m-1,
   t in StartMis(z_S, z_{S-alpha}), s in EndMis(z_S, z_{S+beta}), t<=s.
   Tuples: segments binary words, length in [1,LMAX]; generated with structure (random from few base words). */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#define MM 64
int m, np, pr[8], LMAX;
unsigned W[MM]; int Ln[MM];
static int bit(unsigned w,int t){return (w>>t)&1;}
static int smin(int S,int X){ int a=Ln[S],b=Ln[X],mn=a<b?a:b; for(int t=0;t<mn;t++) if(bit(W[S],t)!=bit(W[X],t)) return t; if(b<a) return b; return -1;}
static int emax(int S,int X){ int d=Ln[X]-Ln[S],best=-1; for(int t=0;t<Ln[S];t++){int u=t+d; if(u>=0&&u<Ln[X]&&bit(W[S],t)!=bit(W[X],u)) best=t;} if(Ln[X]<Ln[S]){int v=Ln[S]-Ln[X]-1; if(v>best)best=v;} return best;}
static int perP(int *v,int p){ int d=m/p; for(int i=0;i<m;i++) if(v[i]!=v[(i+d)%m]) return 0; return 1;}
static int powP(int p){ int d=m/p; for(int i=0;i<m;i++) if(Ln[i]!=Ln[(i+d)%m]||W[i]!=W[(i+d)%m]) return 0; return 1;}
static int ptype(int off){ for(int k=0;k<np;k++) if(off%(m/pr[k])==0) return k; return -1;}
int covered(){ int v[MM]; for(int i=0;i<m;i++) v[i]=Ln[i]; int any=0; for(int k=0;k<np;k++) if(perP(v,pr[k])) any=1; if(!any) return 1;
 int q=m/2;
 for(int S=0;S<m;S++){ int A=smin(S,(S+q)%m), B=emax(S,(S+2)%m); if(A>=0&&B>=0&&A<=B) return 2;
   int C=smin(S,(S-2+m)%m), D=emax(S,(S+q)%m); if(C>=0&&D>=0&&C<=D) return 3; }
 return 0; }
int main(int argc,char**argv){ m=atoi(argv[1]); int LM=atoi(argv[2]);
 int x=m; np=0; for(int d=2;d<=x;d++) if(x%d==0){pr[np++]=d; while(x%d==0)x/=d;}
 unsigned ws[64]; int ls[64]; int nw=0; for(int L=1;L<=LM;L++) for(unsigned w=0;w<(1u<<L);w++){ws[nw]=w;ls[nw]=L;nw++;}
 long tot=0,unc=0; int idx[MM]={0};
 while(1){ for(int i=0;i<m;i++){W[i]=ws[idx[i]];Ln[i]=ls[idx[i]];}
   int isp=0; for(int k=0;k<np;k++) if(powP(pr[k])) isp=1;
   if(!isp){ tot++; if(!covered()) unc++; }
   int j=0; while(j<m){ idx[j]++; if(idx[j]<nw) break; idx[j]=0; j++; } if(j==m) break; }
 printf("exhaustive m=%d seglen<=%d: primitive %ld uncovered %ld\n",m,LM,tot,unc); }
