# Explicit points of Sigma_d for composite N: |sum_k xi_k^r|^2 = d-1 for all r coprime to N, checked numerically for r < 3000.
# The points for d = 19 and d = 29 show why n = 18 and n = 28 are not excluded.  Needs numpy.
import numpy as np
from math import gcd
e=lambda t: np.exp(2j*np.pi*t)
def check(name,d,xi,rmax=3000):
    N=d*d-d+1; xi=np.array(xi); assert len(xi)==d
    R=[r for r in range(1,rmax) if gcd(r,N)==1]
    err=max(abs(abs((xi**r).sum())**2-(d-1)) for r in R)
    bad={p:round(float(abs((xi**p).sum())**2-(d-1)),3)+0.0 for p in (3,7,13,19,37,271) if N%p==0}
    print("%s: d=%d N=%d max error below 1e-9 for r<%d coprime to N: %s ; F(p) at p|N: %s"%(name,d,N,rmax,err<1e-9,bad))
eta=e(0.1234567)   # an arbitrary point of the unit circle
check("d=5 curve (1,w,w^2,a,a)",5,[1,e(1/3),e(2/3),eta,eta])
check("d=5 order 7 (1,1,z,z^2,z^4)",5,[1,1,e(1/7),e(2/7),e(4/7)])
check("d=5 found numerically (1,-1,a,a w^2,-a w)",5,[1,-1,eta,eta*e(2/3),eta*e(5/6)])
check("d=19 (N=343): 3x{z^2,z^4,z^5,z^6} + eta*mu_7",19,[e(j/7) for j in (2,4,5,6) for _ in range(3)]+[eta*e(j/7) for j in range(7)])
check("d=29 (N=813): 1^13, w^9, (w^2)^7",29,[1]*13+[e(1/3)]*9+[e(2/3)]*7)
