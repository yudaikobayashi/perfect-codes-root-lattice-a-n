# Finite analogue of Lemma 2.1 and Proposition 2.2 for arbitrary tiles (not Lambda_d): G = Z_n, A (+) T = G.
# For every tiling pair: (i) rA (+) T = G for gcd(r,|A|)=1 ; (ii) for prime q | |A|: qA (+) T fails, with h = 1_{qA}*1_T = 0 mod q;
# (iii) every chi != 1 in supp(hat 1_T) is a common zero of hat 1_A(chi^r), gcd(r,|A|)=1 ; (iv) Proposition 2.2: some such chi has hat 1_A(chi^q) != 0.
# Needs numpy.
import numpy as np, itertools
from math import gcd
def primes(k): return [p for p in range(2,k+1) if k%p==0 and all(p%q for q in range(2,p))]
def run(n,a):
    t=n//a
    def diffmask(S):
        m=0
        for x in S:
            for y in S: m|=1<<((x-y)%n)
        return m
    As=[(0,)+c for c in itertools.combinations(range(1,n),a-1)]
    Ts=[(0,)+c for c in itertools.combinations(range(1,n),t-1)]
    dA=np.array([diffmask(S) for S in As],dtype=np.uint64); dT=np.array([diffmask(S) for S in Ts],dtype=np.uint64)
    z=np.exp(2j*np.pi*np.arange(n)/n)
    npairs=0; viol=[0,0,0,0]; nonsub=0
    for i,S in enumerate(Ts):
        idx=np.nonzero((dA & dT[i])==1)[0]
        for j in idx:
            A=As[j]; npairs+=1
            ind=np.zeros(n,dtype=np.int64); ind[list(S)]=1
            def h(r):
                out=np.zeros(n,dtype=np.int64)
                for x in A: out+=np.roll(ind,(r*x)%n)
                return out
            for r in range(1,n):
                if gcd(r,a)==1 and not (h(r)==1).all(): viol[0]+=1
            hatT=np.array([sum(z[(c*x)%n] for x in S) for c in range(n)])
            hatA=lambda c: sum(z[(c*x)%n] for x in A)
            supp=[c for c in range(1,n) if abs(hatT[c])>1e-8]
            for c in supp:
                if any(abs(hatA(c*r))>1e-8 for r in range(1,n) if gcd(r,a)==1): viol[2]+=1
            for q in primes(a):
                hq=h(q)
                if (hq%q).any() : viol[1]+=1
                if not any(abs(hatA(c*q))>1e-8 for c in supp): viol[3]+=1
    print("n=%d |A|=%d: %d tiling pairs; violations (dilation, mod q, common zero, Prop 2.2) = %s"%(n,a,npairs,viol),flush=True)
for n,a in [(12,6),(12,4),(18,6),(18,9),(16,4),(16,8),(20,4),(24,4),(24,6),(27,9)]:
    run(n,a)
