import numpy as np, sys
M=int(sys.argv[1]); b=np.fromfile(sys.argv[2],dtype=np.uint8)[:M+1].astype(np.float64)
L=1<<26; assert 2*M+1<=L
F=np.fft.rfft(b,L); r=np.fft.irfft(F*F,L)[:M+1]
ri=np.rint(r).astype(np.int64); print('max dev from integer',float(np.abs(r-ri).max()))
A=np.nonzero(b)[0]; print('|A|',len(A),'sum r',int(ri.sum()),'|A|^2',len(A)**2, 'full sum check n/a (truncated)')
np.save('r_counts.npy',ri.astype(np.int32))
print('missing m in [4,M]:',int((ri[4:]==0).sum()))
gaps=np.diff(A); i=int(gaps.argmax()); print('max gap in A',int(gaps[i]),int(A[i]),int(A[i+1]))
iv=[(100,1000),(1000,10000),(10000,100000),(100000,1000000),(1000000,2000000),(2000000,10000000),(10000000,M)]
for lo,hi in iv:
    s=ri[lo:hi+1]; mn=int(s.min()); mx=int(s.max())
    print(f'[{lo},{hi}] min {mn} at {lo+int(np.argmax(s==mn))}  max {mx} at {lo+int(np.argmax(s==mx))}')
# sampled exact check
rng=np.random.default_rng(1); bb=b.astype(bool)
bad=0
for m in list(rng.integers(4,M,2000))+[40391,1372105,114243,1293633]:
    m=int(m); a=A[A<=m]; ex=int(bb[m-a].sum())
    if ex!=ri[m]: bad+=1
print('sample exact mismatches',bad)
import hashlib; print('sha256 A bitmap',hashlib.sha256(b.astype(np.uint8).tobytes()).hexdigest())
