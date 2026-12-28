/* check for r2q-D.md: N(S,+-2) patterns (partner S+q, S+-2) on R_{2q} tuples; random structured mode.
   usage: m LMAX N seed ; gcc -O2 */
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
int main(int argc,char**argv){ m=atoi(argv[1]); LMAX=atoi(argv[2]); long N=atol(argv[3]); srand(atoi(argv[4]));
 int x=m; np=0; for(int d=2;d<=x;d++) if(x%d==0){pr[np++]=d; while(x%d==0)x/=d;}
 long prim=0,unc=0;
 for(long it=0;it<N;it++){
   /* structured generation: choose base words and a coloring of indices with few classes, then mutate */
   int nb=1+rand()%3; unsigned bw[3]; int bl[3]; for(int j=0;j<nb;j++){bl[j]=1+rand()%LMAX; bw[j]=rand()&((1u<<bl[j])-1);}
   int mode=rand()%4;
   for(int i=0;i<m;i++){ int c; if(mode==0) c=rand()%nb; else if(mode==1) c=(i%pr[0]==0)?0:(nb>1?1:0); else if(mode==2) c=(i%pr[1]==0)?0:(nb>1?1:0); else c=((i%pr[0])+(i%pr[1]))%nb; W[i]=bw[c]; Ln[i]=bl[c]; }
   int nm=rand()%3; for(int j=0;j<nm;j++){ int i=rand()%m; int op=rand()%3; if(op==0&&Ln[i]>0) W[i]^=1u<<(rand()%Ln[i]); else if(op==1&&Ln[i]<LMAX){ W[i]|=(rand()&1u)<<Ln[i]; Ln[i]++; } else if(Ln[i]>1){ Ln[i]--; W[i]&=(1u<<Ln[i])-1; } }
   /* optionally force length vector periodic: copy lengths along p-shift */
   int isp=0; for(int k=0;k<np;k++) if(powP(pr[k])) isp=1; if(isp) continue; prim++;
   if(!covered()){ unc++; if(unc<=5){ for(int i=0;i<m;i++){ for(int t=0;t<Ln[i];t++) putchar('0'+bit(W[i],t)); putchar(i<m-1?',':'\n'); } } }
 }
 printf("m=%d primitive tested %ld uncovered %ld\n",m,prim,unc); }
