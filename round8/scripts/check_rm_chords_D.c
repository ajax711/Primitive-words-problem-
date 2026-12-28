/* Non-crossing defect-chord and fan certificates on R_m = (a(ab+)+)^m, abstract tuples of binary segments.
   A tuple is covered if (G) its length vector is not invariant under any shift m/p, or (C) for some rotation
   (cut at a segment boundary) there is, for every prime p | m, a defect chord of type p (segments i, i + k m/p
   that differ), start- or end-aligned at its first mismatch, such that the chosen chords are pairwise
   non-crossing (each chord = push interval before pop interval; two chords are compatible iff one chord's two
   intervals lie in a single region of the other).  (C) certificates are sound and give CF pieces (one stack,
   nested/sequential arcs).  A fan = one segment S compared (all start- or all end-aligned, each at its own first
   mismatch) with several partners all after S (push once with multiplicity, pop in turn) or all before S.  Usage: check_rm_chords_D m LMAX N seed [eqlen]
   gcc -O2 -o check_rm_chords_D check_rm_chords_D.c */
#include <stdio.h>
#include <stdlib.h>
#define MM 64
int m, np, pr[8], LMAX;
unsigned W[MM]; int Ln[MM];
static int bit(unsigned w,int t){return (w>>t)&1;}
typedef struct { int k; int a[8],b[8]; int mask; } Ob; /* intervals [a_i,b_i) in increasing order */
static Ob obs[20000]; static int nob;
static int gapof(const Ob*A,int s,int e){ /* index g of gap containing [s,e): gap g between interval g-1 and g */
  if(e<=A->a[0]) return 0; for(int g=1;g<A->k;g++) if(s>=A->b[g-1]&&e<=A->a[g]) return g; if(s>=A->b[A->k-1]) return A->k; return -1; }
static int inone(const Ob*A,const Ob*B){ int g=gapof(A,B->a[0],B->b[0]); if(g<0) return 0; for(int i=1;i<B->k;i++) if(gapof(A,B->a[i],B->b[i])!=g) return 0; return 1; }
static int comp(const Ob*A,const Ob*B){ return inone(A,B)||inone(B,A); }
static int firstmis(int i,int j){ int mn=Ln[i]<Ln[j]?Ln[i]:Ln[j]; for(int t=0;t<mn;t++) if(bit(W[i],t)!=bit(W[j],t)) return t; return Ln[i]==Ln[j]?-1:mn; }
static int firstmisend(int i,int j){ int mn=Ln[i]<Ln[j]?Ln[i]:Ln[j]; for(int e=0;e<mn;e++) if(bit(W[i],Ln[i]-1-e)!=bit(W[j],Ln[j]-1-e)) return e; return Ln[i]==Ln[j]?-1:mn; }
static int eqseg(int i,int j){ return Ln[i]==Ln[j]&&W[i]==W[j]; }
static int powP(int p){ int d=m/p; for(int i=0;i<m;i++) if(!eqseg(i,(i+d)%m)) return 0; return 1;}
static int lenper(int p){ int d=m/p; for(int i=0;i<m;i++) if(Ln[i]!=Ln[(i+d)%m]) return 0; return 1;}
static int ptypeoff(int off){ int msk=0; for(int k=0;k<np;k++) if(off%(m/pr[k])==0) msk|=1<<k; return msk; }
static int full;
static int sel[8];
static int search(int covered,int depth,int from){ if(covered==full) return 1; if(depth>=np) return 0;
  /* lowest uncovered prime must be covered by some object */
  int k=0; while(covered>>k&1) k++;
  for(int x=0;x<nob;x++){ if(!(obs[x].mask>>k&1)) continue; if(obs[x].mask&covered) continue; int ok=1;
    for(int y=0;y<depth;y++) if(!comp(&obs[sel[y]],&obs[x])){ok=0;break;} if(!ok) continue; sel[depth]=x; if(search(covered|obs[x].mask,depth+1,0)) return 1; }
  return 0; }
static int st[MM];
static void addfan(int S,int side,int dir,int *partners,int np2,int msk){ /* side 0 start-aligned, 1 end-aligned; dir +1 partners after */
  Ob o; o.k=np2+1; o.mask=msk; int mx=0, ts[8];
  for(int j=0;j<np2;j++){ int P=partners[j]; int t= side==0? firstmis(S,P): firstmisend(S,P); if(t<0) return; ts[j]=t; if(t>mx) mx=t; }
  /* order partners by position */
  int idx[8]; for(int j=0;j<np2;j++) idx[j]=j; for(int a=0;a<np2;a++) for(int b=a+1;b<np2;b++) if(st[partners[idx[b]]]<st[partners[idx[a]]]){int t=idx[a];idx[a]=idx[b];idx[b]=t;}
  int pos=0; int Sa = side==0? st[S] : st[S]+Ln[S]-mx; int Sb = side==0? st[S]+mx : st[S]+Ln[S];
  if(dir>0){ o.a[0]=Sa;o.b[0]=Sb; pos=1; }
  for(int j=0;j<np2;j++){ int P=partners[idx[j]], t=ts[idx[j]]; int a= side==0? st[P]: st[P]+Ln[P]-t; o.a[pos]=a; o.b[pos]=a+t; pos++; }
  if(dir<0){ o.a[pos]=Sa;o.b[pos]=Sb; pos++; }
  for(int i=0;i+1<o.k;i++) if(o.b[i]>o.a[i+1]) return; /* must be increasing, disjoint */
  if(nob<20000) obs[nob++]=o; }
int covered(){ int any=0; for(int k=0;k<np;k++) if(lenper(pr[k])) any=1; if(!any) return 1;
  full=(1<<np)-1;
  for(int c=0;c<m;c++){
    int pos=0; for(int r=0;r<m;r++){ st[(c+r)%m]=pos; pos+=Ln[(c+r)%m]; }
    nob=0;
    for(int S=0;S<m;S++) for(int side=0;side<2;side++) for(int dir=-1;dir<=1;dir+=2){
      /* partner options per prime on that side */
      int opt[8][32], no[8];
      for(int k=0;k<np;k++){ no[k]=0; int d=m/pr[k]; for(int kk=1;kk<pr[k];kk++){ int P=(S+kk*d)%m; if(eqseg(S,P)) continue; if(dir>0 && st[P]<=st[S]) continue; if(dir<0 && st[P]>=st[S]) continue; opt[k][no[k]++]=P; } }
      /* all nonempty subsets of primes, all partner choices */
      for(int msk=1;msk<=full;msk++){ int ks[8],nk=0; int ok=1; for(int k=0;k<np;k++) if(msk>>k&1){ if(!no[k]){ok=0;break;} ks[nk++]=k; } if(!ok) continue;
        int ch[8]={0}; while(1){ int partners[8]; for(int j=0;j<nk;j++) partners[j]=opt[ks[j]][ch[j]]; 
          /* distinct partners required */ int dist=1; for(int a=0;a<nk;a++) for(int b=a+1;b<nk;b++) if(partners[a]==partners[b]) dist=0;
          if(dist) addfan(S,side,dir,partners,nk,msk);
          int j=0; while(j<nk){ ch[j]++; if(ch[j]<no[ks[j]]) break; ch[j]=0; j++; } if(j==nk) break; } } }
    if(search(0,0,0)) return 2; }
  return 0; }
int main(int argc,char**argv){ m=atoi(argv[1]); LMAX=atoi(argv[2]); long N=atol(argv[3]); srand(atoi(argv[4])); int eqlen=argc>5?atoi(argv[5]):0;
  int x=m; np=0; for(int d=2;d<=x;d++) if(x%d==0){pr[np++]=d; while(x%d==0)x/=d;}
  long prim=0,unc=0;
  for(long it=0;it<N;it++){
    int nb=2+rand()%2; unsigned bw[3]; int bl[3]; int L0=1+rand()%LMAX;
    for(int j=0;j<nb;j++){bl[j]=eqlen?L0:1+rand()%LMAX; bw[j]=rand()&((1u<<bl[j])-1);}
    int mode=rand()%5;
    for(int i=0;i<m;i++){ int c;
      if(mode==0) c=rand()%nb;
      else { /* colour by a random function of CRT residues: makes words close to several powers at once */
        int a=i%pr[rand()%np]; c=(a*7+ (mode>2? i%pr[np-1]:0))%nb; if(mode==4) c=((i%pr[0])==0)+((i%pr[1])==0) ; c%=nb; }
      W[i]=bw[c]; Ln[i]=bl[c]; }
    if(eqlen==2){ /* XOR of a (m/p)-periodic sequence of vectors for each prime p: no linear certificate */
      int L=1+rand()%LMAX; unsigned comp[8][MM]; 
      for(int k=0;k<np;k++){ int d=m/pr[k]; for(int r=0;r<d;r++){ comp[k][r]=0; if(rand()%3==0) comp[k][r]=rand()&((1u<<L)-1); } }
      for(int i=0;i<m;i++){ unsigned v=0; for(int k=0;k<np;k++) v^=comp[k][i%(m/pr[k])]; W[i]=v; Ln[i]=L; } }
    int nm= eqlen==2 ? 0 : rand()%3; for(int j=0;j<nm;j++){ int i=rand()%m; if(Ln[i]>0) W[i]^=1u<<(rand()%Ln[i]); }
    int isp=0; for(int k=0;k<np;k++) if(powP(pr[k])) isp=1; if(isp) continue; prim++;
    if(!covered()){ unc++; if(unc<=8){ for(int i=0;i<m;i++){ for(int t=0;t<Ln[i];t++) putchar('0'+bit(W[i],t)); putchar(i<m-1?',':'\n'); } } }
  }
  printf("m=%d primitive tested %ld uncovered %ld\n",m,prim,unc); }
