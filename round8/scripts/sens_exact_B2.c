/* B2 wave 8/10: exact concatenation L = E1.E2 of S3 folds on B = {X0, X1}^m.
   Prints the positive count, the maximal sensitivity among positives (a lower bound on C1(m)), and C1(m) exactly for m <= 14
   (C1 = max over positive fillings of the least number of fixed blocks forcing membership; -1 if not computed).
   Usage: sens_exact_B2 G1 T1 G2 T2 X0 X1 MMIN MMAX [NEUTRAL]
   NEUTRAL (optional, wave 10): a 0/1 string of length d; residue r = (p+q-1) mod d is neutral for a piece [p,q) if NEUTRAL[r]=1.
   Then also prints how many positives have a witness cut that is neutral for both pieces.
   DUMP (optional 10th argument, wave 11): if present, also prints per m a line "F <m> <flags>", flags[z] = 0 (negative),
   1 (positive, no neutral witness), 2 (positive with a neutral witness).
   G = four permutation indices (0..5) for pairs 00,01,10,11; T = one index; permutations in lexicographic order. */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
static int perm[6][3] = {{0,1,2},{0,2,1},{1,0,2},{1,2,0},{2,0,1},{2,1,0}};
static int mt[6][6];
static int idx(int a,int b,int c){for(int i=0;i<6;i++) if(perm[i][0]==a&&perm[i][1]==b&&perm[i][2]==c) return i; return -1;}
int main(int argc,char**argv){
  int g1[4],g2[4],T1,T2; for(int i=0;i<4;i++){g1[i]=argv[1][i]-'0';g2[i]=argv[3][i]-'0';}
  T1=atoi(argv[2]);T2=atoi(argv[4]); char*X0=argv[5],*X1=argv[6]; int d=strlen(X0);
  int mmin=atoi(argv[7]),mmax=atoi(argv[8]); char*neu=argc>9?argv[9]:0;
  for(int p=0;p<6;p++)for(int q=0;q<6;q++){ /* x then y: (x*y)[i] = y[x[i]] as in the Python */
    int r[3]; for(int i=0;i<3;i++) r[i]=perm[q][perm[p][i]]; mt[p][q]=idx(r[0],r[1],r[2]);}
  for(int m=mmin;m<=mmax;m++){
    int n=m*d; long N=1L<<m; char*pos=malloc(N); char w[4096]; int pre[4097],suf[4097]; if(n>4096){fprintf(stderr,"word too long\n");return 1;}
    long npos=0,nneu=0; char*fl=malloc(N+1); fl[N]=0;
    for(long z=0;z<N;z++){
      for(int k=0;k<m;k++) memcpy(w+k*d,((z>>k)&1)?X1:X0,d);
      for(int c=0;c<=n;c++){int x=0; for(int t=0;t<c/2;t++) x=mt[x][g1[2*(w[t]-'0')+(w[c-1-t]-'0')]]; pre[c]=x;}
      for(int c=0;c<=n;c++){int x=0; for(int t=0;t<c/2;t++) x=mt[x][g2[2*(w[n-1-t]-'0')+(w[n-c+t]-'0')]]; suf[c]=x;}
      int ok=0; for(int c=1;c<n&&!ok;c++) if(pre[c]==T1&&suf[n-c]==T2) ok=1;
      pos[z]=ok; npos+=ok; fl[z]=ok?'1':'0';
      if(neu&&ok){int okn=0; for(int c=1;c<n&&!okn;c++) if(pre[c]==T1&&suf[n-c]==T2&&neu[(c-1)%d]=='1'&&neu[(c+n-1)%d]=='1') okn=1; nneu+=okn; if(okn) fl[z]='2';}}
    int ms=-1; long cnt=0;
    for(long z=0;z<N;z++) if(pos[z]){int s=0; for(int k=0;k<m;k++) if(!pos[z^(1L<<k)]) s++; if(s>ms){ms=s;cnt=0;} if(s==ms)cnt++;}
    int c1=-1;
    if(m<=14&&!neu){ /* exact certificate complexity C1(m) */
      char*best=malloc(N); char*allpos=malloc(N); memset(best,99,N);
      for(long S=0;S<N;S++){ int pc=__builtin_popcountl(S);
        for(long k=0;k<N;k++) allpos[k]=1;
        for(long z=0;z<N;z++) if(!pos[z]) allpos[z&S]=0;
        for(long z=0;z<N;z++) if(pos[z]&&allpos[z&S]&&best[z]>pc) best[z]=pc;}
      for(long z=0;z<N;z++) if(pos[z]&&best[z]>c1) c1=best[z];
      free(best);free(allpos);}
    printf("m=%d positives=%ld/%ld max-sensitivity=%d (attained by %ld) C1=%d",m,npos,N,ms,cnt,c1);
    if(neu) printf(" neutral-witnessed=%ld",nneu); printf("\n");
    if(argc>10) printf("F %d %s\n",m,fl); free(fl); fflush(stdout); free(pos);}
  return 0;}
