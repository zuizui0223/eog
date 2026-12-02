"""Exact finite reference: continuous duration uncertainty, not online policy."""
from fractions import Fraction as F
from itertools import combinations, product
import json


def subsets(xs):
    for k in range(len(xs)+1):
        yield from combinations(xs,k)


def validate(ds,l,u,T):
    assert ds and len(l)==len(u)>0 and all(len(d)==len(l) for d in ds)
    assert all(0<a<=b for a,b in zip(l,u)) and sum(l)<=T<=sum(u)
    assert all(x>=0 for d in ds for x in d)


def allocate(l,u,T):
    w=list(l); remaining=T-sum(w)
    for i in range(len(w)):
        z=min(remaining,u[i]-w[i]);w[i]+=z;remaining-=z
    assert remaining==0 and all(a<=x<=b for a,x,b in zip(l,w,u))
    return tuple(w)


def value(ds,w):
    return min(max(x/y for x,y in zip(d,w)) for d in ds)


def possible(ds,l,u,T):
    vals=[]
    for d in ds:
        bounds=[x/y for x,y in zip(d,u)]
        for S in subsets(range(len(l))):
            if S:
                den=T-sum(l[i] for i in range(len(l)) if i not in S)
                bounds.append(sum(d[i] for i in S)/den)
        vals.append(max(bounds))
    return min(vals)


def fixed(ds,l,u,T):
    m=[max(l[i],T-sum(u[j] for j in range(len(u)) if j!=i)) for i in range(len(l))]
    return min(max(x/y for x,y in zip(d,m)) for d in ds)


def adaptive(ds,l,u,T):
    validate(ds,l,u,T)
    n=len(l);best=F(-1);witness=None
    for choice in product(range(n),repeat=len(ds)):
        c={}
        for d,i in zip(ds,choice):
            c[i]=min(c.get(i,d[i]),d[i])
        bounds=[x/l[i] for i,x in c.items()]
        for S in subsets(tuple(c)):
            den=T-sum(u[i] for i in range(n) if i not in S)
            if den>0:bounds.append(sum(c[i] for i in S)/den)
        z=min(bounds)
        if z>best:
            caps=tuple(min(u[i],c[i]/z) if z>0 and i in c else u[i] for i in range(n))
            w=allocate(l,caps,T)
            assert min(c[i]/w[i] for i in c)==z
            best,witness=z,w
    assert value(ds,witness)==best
    return best,witness


def solve_linear(A,b):
    n=len(b);m=[list(r)+[v] for r,v in zip(A,b)]
    for i in range(n):
        pivot=next((j for j in range(i,n) if m[j][i]),None)
        if pivot is None:return None
        m[i],m[pivot]=m[pivot],m[i];p=m[i][i];m[i]=[v/p for v in m[i]]
        for j in range(n):
            if j!=i:
                p=m[j][i];m[j]=[x-p*y for x,y in zip(m[j],m[i])]
    return tuple(row[-1] for row in m)


def arrangement(ds,l,u,T):
    # Independent exact oracle: vertices of all ratio-order chambers.
    n=len(l);h=set()
    for i in range(n):
        row=tuple(F(j==i) for j in range(n));h.update(((row,l[i]),(row,u[i])))
    for i,j in combinations(range(n),2):
        for a in {d[i] for d in ds}:
            for b in {d[j] for d in ds}:
                row=tuple(-b if k==i else a if k==j else F(0) for k in range(n))
                if any(row):h.add((row,F(0)))
    pts=set()
    for H in combinations(sorted(h),n-1):
        w=solve_linear([(F(1),)*n]+[x[0] for x in H],[T]+[x[1] for x in H])
        if w is not None and all(a<=x<=b for a,x,b in zip(l,w,u)):pts.add(w)
    vals=[value(ds,w) for w in pts]
    assert vals
    return min(vals),max(vals),len(pts)


def coverage_two(ds,l,u,T,v):
    lo=max(l[0],T-u[1]);hi=min(u[0],T-l[1]);assert lo<hi and v>0
    intervals=sorted((max(lo,d[0]/v),min(hi,T-d[1]/v)) for d in ds)
    out=[]
    for a,b in intervals:
        if a>b:continue
        if out and a<=out[-1][1]:out[-1]=(out[-1][0],max(out[-1][1],b))
        else:out.append((a,b))
    return sum(b-a for a,b in out)/(hi-lo),out


def case(name,ds,l,u,T):
    ds=tuple(tuple(map(F,d)) for d in ds);l=tuple(map(F,l));u=tuple(map(F,u));T=F(T)
    v,w=adaptive(ds,l,u,T);p=possible(ds,l,u,T);f=fixed(ds,l,u,T)
    op,ov,k=arrangement(ds,l,u,T)
    assert (p,v)==(op,ov) and p<=v<=f
    return dict(name=name,possible=str(p),adaptive=str(v),fixed=str(f),worst_schedule=list(map(str,w)),oracle_vertices=k,ratio_fixed_adaptive=str(f/v) if v else None)


def audit():
    a=case('interior_worst_2',[(1,3),(3,1)],[1,1],[3,3],4)
    assert (a['possible'],a['adaptive'],a['fixed'])==('1','3/2','3')
    cov,intervals=coverage_two(((F(1),F(3)),(F(3),F(1))),(F(1),F(1)),(F(3),F(3)),F(4),F(5,4))
    assert cov==F(3,5) and intervals==[(F(1),F(8,5)),(F(12,5),F(3))]
    a.update(coverage_at_5_over_4=str(cov),feasible_w1_intervals=[[str(x),str(y)] for x,y in intervals])
    rows=[a]
    for e in (F(1,4),F(1,10),F(1,100),F(1,1000)):
        r=case('epsilon_'+str(e),[(e,1-e),(1-e,e)],[e,e],[1-e,1-e],1)
        assert F(r['adaptive'])==2*(1-e) and F(r['fixed'])==(1-e)/e and F(r['ratio_fixed_adaptive'])==1/(2*e)
        rows.append(r)
    r=case('interior_worst_3',[(1,4,1),(4,1,1),(1,1,4)],[1,1,1],[4,4,4],6)
    assert (r['possible'],r['adaptive'],r['fixed'])==('1','2','4');rows.append(r)
    r=case('fixed_schedule',[(1,3),(3,1)],[2,2],[2,2],4)
    assert r['possible']==r['adaptive']==r['fixed']=='3/2';rows.append(r)
    r=case('zero_demand_path',[(0,0),(1,2)],[1,1],[3,3],4)
    assert r['possible']==r['adaptive']==r['fixed']=='0';rows.append(r)
    r=case('partial_zero',[(0,1),(1,0)],[F(1,10)]*2,[F(9,10)]*2,1)
    assert r['adaptive']=='2' and r['fixed']=='10';rows.append(r)
    return dict(scope='Exact constructed theory witnesses, no empirical frequency or biology.',cases=rows,independent_arrangement_checks=len(rows)*2,mismatches=0)


if __name__=='__main__':
    print(json.dumps(audit(),indent=2))
