/* Exhaustive check of the R6 Cover Lemma (R4/reports/r6.md sec. 3) on abstract 6-tuples of binary words.
   Definitions copied from r6/cover3lib.py: startmis, endmis, per, lencert, covered(slack=0).
   Mode V3: lengths (p,q,r,p,q,r); mode V2: lengths (p,q,p,q,p,q).  Tuples with length vector outside
   V2 u V3 are covered by the length certificate and are skipped.
   Usage: check_r6cover_D MODE MAXSUM    (MODE 3 or 2; MAXSUM bounds p+q+r resp. p+q)
   gcc -O2 -o check_r6cover_D check_r6cover_D.c */
#include <stdio.h>
#include <stdlib.h>
typedef struct { unsigned w; int n; } W;
static int bit(W x,int t){ return (x.w>>t)&1; }
static int eq(W x,W y){ return x.n==y.n && x.w==y.w; }
static int pc(W x){ return __builtin_popcount(x.w); }
/* min of startmis(S,X), or -1 if empty */
static int smin(W S,W X){ int m=S.n<X.n?S.n:X.n; for(int t=0;t<m;t++) if(bit(S,t)!=bit(X,t)) return t;
  if(X.n<S.n) return X.n; return -1; }
/* max of endmis(S,X) or -1 */
static int emax(W S,W X){ int d=X.n-S.n; int best=-1;
  for(int t=0;t<S.n;t++){ int u=t+d; if(u>=0&&u<X.n&&bit(S,t)!=bit(X,u)) best=t; }
  if(X.n<S.n){ int v=S.n-X.n-1; if(v>best) best=v; }
  return best; }
static int per(int*v){ return (v[0]==v[3]&&v[1]==v[4]&&v[2]==v[5])||(v[0]==v[2]&&v[2]==v[4]&&v[1]==v[3]&&v[3]==v[5]); }
static int lencert(W*z){ int o[6],c[6]; for(int i=0;i<6;i++){o[i]=pc(z[i]); c[i]=z[i].n-o[i];} return !per(o)||!per(c); }
static int covered(W*z){
  if(getenv("USE_COUNTS") && lencert(z)) return 1;
  for(int S=0;S<6;S++){ W sq=z[(S+3)%6];
    int A=smin(z[S],sq), B=emax(z[S],z[(S+2)%6]); if(A>=0&&B>=0&&A<=B) return 2;
    int C=smin(z[S],z[(S+4)%6]), D=emax(z[S],sq); if(C>=0&&D>=0&&C<=D) return 3; }
  return 0; }
static int prim(W*z){ int sq=eq(z[0],z[3])&&eq(z[1],z[4])&&eq(z[2],z[5]);
  int cu=eq(z[0],z[2])&&eq(z[2],z[4])&&eq(z[1],z[3])&&eq(z[3],z[5]); return !(sq||cu); }
static void pr(W*z){ for(int i=0;i<6;i++){ for(int t=0;t<z[i].n;t++) putchar('0'+bit(z[i],t)); putchar(i<5?',':'\n'); } }
int main(int argc,char**argv){ int mode=atoi(argv[1]), MS=atoi(argv[2]); long tot=0,unc=0,shown=0;
  int L[6];
  if(mode==3){
   for(int p=1;p<=MS;p++)for(int q=1;p+q<=MS;q++)for(int r=1;p+q+r<=MS;r++){
    if(p==q&&q==r) {} /* equal lengths: proved (Lemma 3.1), still check */
    L[0]=L[3]=p;L[1]=L[4]=q;L[2]=L[5]=r;
    long lim[6]; for(int i=0;i<6;i++) lim[i]=1L<<L[i];
    W z[6]; for(int i=0;i<6;i++) z[i].n=L[i];
    for(long a=0;a<lim[0];a++)for(long b=0;b<lim[1];b++)for(long c=0;c<lim[2];c++)
    for(long d=0;d<lim[3];d++)for(long e=0;e<lim[4];e++)for(long f=0;f<lim[5];f++){
      z[0].w=a;z[1].w=b;z[2].w=c;z[3].w=d;z[4].w=e;z[5].w=f;
      if(!prim(z)) continue; tot++;
      if(!covered(z)){ unc++; if(shown<20){shown++; pr(z);} } }
   }
  } else {
   for(int p=1;p<=MS;p++)for(int q=1;p+q<=MS;q++){
    L[0]=L[2]=L[4]=p;L[1]=L[3]=L[5]=q;
    long lim[6]; for(int i=0;i<6;i++) lim[i]=1L<<L[i];
    W z[6]; for(int i=0;i<6;i++) z[i].n=L[i];
    for(long a=0;a<lim[0];a++)for(long b=0;b<lim[1];b++)for(long c=0;c<lim[2];c++)
    for(long d=0;d<lim[3];d++)for(long e=0;e<lim[4];e++)for(long f=0;f<lim[5];f++){
      z[0].w=a;z[1].w=b;z[2].w=c;z[3].w=d;z[4].w=e;z[5].w=f;
      if(!prim(z)) continue; tot++;
      if(!covered(z)){ unc++; if(shown<20){shown++; pr(z);} } }
   }
  }
  printf("mode V%d maxsum %d: primitive tuples %ld, uncovered %ld\n",mode,MS,tot,unc); return 0; }
