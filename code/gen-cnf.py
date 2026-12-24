# CNF for the local problem B(d) of Section 4 (and a stronger variant C(d)).  Usage: python gen-cnf.py d B|C out.cnf
# If B(d) is unsatisfiable, A_{d-1} has no 1-perfect code.
# Variables: level-3 points of A_{d-1} (sorted).  B: each level-2 point a has exactly one S-point in a+Lam;
# each level-3 point x has at most one S-point in x+Lam.  C: also at most one for level-4 points.
import sys, itertools, hashlib
d=int(sys.argv[1]); variant=sys.argv[2]; out=sys.argv[3]
roots=[]
for k in range(d):
    for l in range(d):
        if k!=l:
            v=[0]*d; v[k]=1; v[l]=-1; roots.append(tuple(v))
zero=tuple([0]*d); Lam=[zero]+roots
add=lambda a,b: tuple(x+y for x,y in zip(a,b))
level=lambda v: sum(x for x in v if x>0)
L1=set(roots); L2={add(a,b) for a in L1 for b in L1}; L3={add(a,b) for a in L2 for b in L1}
cand=sorted(v for v in L3 if level(v)==3); var={v:i+1 for i,v in enumerate(cand)}
pts=sorted(set(add(t,l) for t in cand for l in Lam))
cl=set(); ncov=0
for x in pts:
    c=sorted(var[add(x,l)] for l in Lam if add(x,l) in var); lv=level(x)
    if lv==2: cl.add(tuple(c)); ncov+=1
    if lv==2 or lv==3 or (lv==4 and variant=='C'):
        for a,b in itertools.combinations(c,2): cl.add((-b,-a))
cl=sorted(cl,key=lambda c:(len(c),c))
with open(out,'w',newline='\n') as f:
    f.write("c local problem %s(%d); variable i = i-th level-3 point of A_%d in lexicographic order\n"%(variant,d,d-1))
    f.write("p cnf %d %d\n"%(len(cand),len(cl)))
    for c in cl: f.write(" ".join(map(str,c))+" 0\n")
print("d",d,variant,"vars",len(cand),"level-2 points",ncov,"clauses",len(cl),"sha256",hashlib.sha256(open(out,"rb").read()).hexdigest())
