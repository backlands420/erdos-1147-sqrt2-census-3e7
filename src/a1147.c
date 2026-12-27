// A={n>=2 : ||sqrt2 n^2|| < 1/ln n}. exact remainder via 128-bit isqrt, fraction in long double.
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <stdint.h>
typedef unsigned long long u64; typedef __uint128_t u128;
static u64 isqrt128(u128 v){ u64 x=(u64)sqrtl((long double)v); while((u128)x*x>v) x--; while((u128)(x+1)*(x+1)<=v) x++; return x; }
int main(int argc,char**argv){
  u64 M=strtoull(argv[1],0,10); FILE*f=fopen(argv[2],"wb"); unsigned char*b=calloc(M+1,1);
  u64 cnt=0,border=0; long double minm=1; u64 minn=0;
  for(u64 n=2;n<=M;n++){
    u128 n2=(u128)n*n; u128 v=2*n2*n2; u64 s=isqrt128(v); u128 r=v-(u128)s*s; // x-s = r/(x+s)
    long double x=sqrtl(2.0L)*(long double)n*(long double)n; long double fr=(long double)r/(x+(long double)s);
    long double d=fr<0.5L?fr:1.0L-fr; long double t=1.0L/logl((long double)n); long double mg=fabsl(d-t);
    if(mg<minm){minm=mg;minn=n;} if(mg<1e-6L) border++;
    if(d<t){b[n]=1;cnt++;}
  }
  fwrite(b,1,M+1,f); fclose(f);
  printf("M=%llu |A|=%llu borderline(<1e-6)=%llu min margin %.3Le at n=%llu\n",M,cnt,border,minm,minn);
  // checkpoints
  u64 c=0; u64 cp=100; for(u64 n=2;n<=M;n++){ c+=b[n]; if(n==cp){printf("  |A∩[2,%llu]|=%llu\n",cp,c); cp*=10;} }
  return 0;
}
