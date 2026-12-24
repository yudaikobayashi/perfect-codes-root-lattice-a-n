# Positive control: lattice tilings from cyclic planar difference sets (PDS), found by backtracking, n = 2,3,4,5,7,8,9.
# For every nontrivial character t of Z_N check
#  (1) F(r) = 0 for gcd(r,N) = 1 (floating point, 1e-8), (2) the type: M is invariant under mu_p (exact), Lemma 3.2,
#  (3) F(q) != 0 implies type q, (4) alpha = pi(D) in Z[zeta_{p'^b}] has |alpha|^2 = d-1 (floating point),
#  (5) the point of Proposition 2.2 exists for each prime q | N.
import sys, cmath
from math import gcd, pi
def pds(N,k):
    sol=[0,1]; used={1,N-1}
    def rec(start):
        if len(sol)==k: return True
        for x in range(start,N):
            ds=[(x-a)%N for a in sol]; dd=ds+[(-y)%N for y in ds]
            if len(set(dd))==len(dd) and not (set(dd)&used):
                used.update(dd); sol.append(x)
                if rec(x+1): return True
                sol.pop(); used.difference_update(dd)
        return False
    return sol if rec(2) else None
def fac(n):
    f={}; p=2
    while p*p<=n:
        while n%p==0: f[p]=f.get(p,0)+1; n//=p
        p+=1
    if n>1: f[n]=f.get(n,0)+1
    return f
for n in (2,3,4,5,7,8,9):
    d=n+1; N=d*d-d+1; D=pds(N,d); fN=fac(N); ps=list(fN)
    ok=True; stats={}
    propV={q:False for q in ps}
    for t in range(1,N):
        # M as a function on Z_N : multiset of t*(a_k-a_l), minus (d-1) at 0
        M=[0]*N
        for a in D:
            for b in D: M[t*(a-b)%N]+=1
        M[0]-=(d-1)
        assert min(M)>=0 and sum(M)==N
        # F(r) = sum_x M[x] zeta^{rx}
        F=lambda r: sum(M[x]*cmath.exp(2j*pi*r*x/N) for x in range(N))
        z=all(abs(F(r))<1e-8 for r in range(1,N) if gcd(r,N)==1)
        types=[p for p in ps if all(M[x]==M[(x+N//p)%N] for x in range(N))]   # M = mu_p * X  <=> M invariant under mu_p
        Fq={q:abs(F(q))>1e-8 for q in ps}
        for q in ps:
            if Fq[q]: propV[q]=True          # sigma charges every t != 0 for a lattice tiling
        # theorem: a point with F(q)!=0 must be of type q
        for q in ps:
            if Fq[q] and q not in types: ok=False
        # alpha for each type p': character of order p'^b on the p'-part
        for p in types:
            o=N//gcd(t,N)             # order of xi (torsion group C_o), p^b || o
            b=0
            while o%(p**(b+1))==0: b+=1
            assert b>=1
            mp=o//p**b                # zeta_o^x -> zeta_o^{x*mp}: a character of C_o, faithful on the Sylow p-subgroup
            alpha=sum(cmath.exp(2j*pi*((t*a)%N//(N//o) % o)*mp/ o) for a in D)   # zeta_o^{x*mp} has order p^b : kills p'-part
            if abs(abs(alpha)**2-(d-1))>1e-8: ok=False; print("  alpha fails",n,t,p,abs(alpha)**2)
        key=(N//gcd(t,N),tuple(types),tuple(sorted(Fq.items())))
        stats[key]=stats.get(key,0)+1
        if not z or not types: ok=False
    print("n=%d N=%d %s PDS=%s ok=%s Proposition 2.2 point for each q: %s"%(n,N,fN,D,ok,propV))
    for k,v in sorted(stats.items()): print("   order %d types %s F(q)!=0 %s : %d characters"%(k[0],k[1],dict(k[2]),v))
