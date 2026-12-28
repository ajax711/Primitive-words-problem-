/* twoprime-D.md sec 1: the two r2q-type patterns alone fail at m = 21 (letters). usage: P Q */
#include <stdio.h>
#include <stdlib.h>
int main(int c,char**v){int P=atoi(v[1]),Q=atoi(v[2]),m=P*Q,u=m/P,w=m/Q; long prim=0,unc=0;
 for(unsigned long x=0;x<(1UL<<m);x++){
  #define Z(i) ((x>>((((i)%m)+m)%m))&1)
  int iu=1,iv=1; for(int i=0;i<m;i++){ if(Z(i)!=Z(i+u)) iu=0; if(Z(i)!=Z(i+w)) iv=0;} if(iu||iv) continue; prim++;
  int cov=0; for(int S=0;S<m&&!cov;S++){ if(Z(S)!=Z(S-u)&&Z(S)!=Z(S+w)) cov=1; if(Z(S)!=Z(S-w)&&Z(S)!=Z(S+u)) cov=1; }
  if(!cov){ unc++; if(unc<=3){ for(int i=0;i<m;i++) putchar('0'+Z(i)); putchar('\n'); } } }
 printf("letters p=%d q=%d primitive %ld uncovered %ld\n",P,Q,prim,unc);}
