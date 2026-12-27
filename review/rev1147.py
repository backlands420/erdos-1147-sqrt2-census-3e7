import sys, math, numpy as np
from decimal import Decimal, getcontext
getcontext().prec=60
lo,hi=int(sys.argv[1]),int(sys.argv[2]); b=np.fromfile(sys.argv[3],dtype=np.uint8)
bad=0; cnt=0; nb=0; M64=(1<<64)-1
for n in range(lo,hi+1):
    s=math.isqrt((2*n**4)<<128)   # floor(sqrt2 n^2 * 2^64)
    f=s&M64; d=min(f,(1<<64)-f)/2**64; t=1.0/math.log(n)
    if abs(d-t)<1e-7:
        nb+=1; ff=math.isqrt((2*n**4)<<400)&((1<<200)-1); fr=Decimal(ff)/Decimal(1<<200); dd=min(fr,1-fr); inA=dd<1/Decimal(n).ln()
    else: inA=d<t
    cnt+=inA
    if bool(inA)!=bool(b[n]): bad+=1
print(lo,hi,'count',cnt,'mismatch',bad,'borderline rechecked',nb)
