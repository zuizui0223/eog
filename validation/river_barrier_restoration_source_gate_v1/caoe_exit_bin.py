"""Exact continuous lag / half-open bin screening; no observed fish data."""
from fractions import Fraction
from itertools import product
import json


def merge(intervals, touching=True):
    out = []
    for l, r in sorted(intervals):
        if l >= r:
            continue
        if out and (l < out[-1][1] or touching and l == out[-1][1]):
            out[-1] = (out[-1][0], max(r, out[-1][1]))
        else:
            out.append((l, r))
    return out


def entry_sets(rows, lo, hi):
    # Rows are independently justified intervals, never interpolated point samples.
    known, closed = [], []
    prev = None
    for l, r, state in sorted(rows):
        if type(l) is not int or type(r) is not int or l >= r or (prev is not None and l < prev):
            raise ValueError('overlapping or invalid environment intervals')
        if state not in ('open', 'closed', 'unknown'):
            raise ValueError('unknown state label')
        prev = r
        l, r = max(l, lo), min(r, hi)
        if l < r and state == 'open':
            known.append((l, r))
        if l < r and state == 'closed':
            closed.append((l, r))
    possible, x = [], lo
    for l, r in merge(closed):
        if x < l:
            possible.append((x, l))
        x = r
    if x < hi:
        possible.append((x, hi))
    return merge(known), possible


def support(intervals, s, e, a, b):
    # Lag intervals are OPEN; equal touching endpoints are not covered.
    lags = merge([(s-r, e-l) for l,r in intervals], touching=False)
    any_lag = any(l < b and a < r for l,r in lags)
    all_lags = any(l < a and b < r for l,r in lags)
    # The closed lag domain [a,b] is connected, so it must fit within one
    # connected component of the union of open compatible-lag intervals.
    def duration(pairs):
        return sum(r-l for l,r in merge((max(l,s),min(r,e)) for l,r in pairs))
    return dict(any_lag=any_lag, all_lags=all_lags,
                union_exit_duration=duration((l+a,r+b) for l,r in intervals),
                common_exit_duration=duration((l+b,r+a) for l,r in intervals))


def classify(rows, bin_, lags):
    s,e = bin_
    a,b = lags
    if any(type(x) is not int for x in (s,e,a,b)) or s >= e or not 0 <= a <= b:
        raise ValueError('require integer half-open bin and closed nonnegative lag range')
    known, possible = entry_sets(rows,s-b,e-a)
    k = support(known,s,e,a,b)
    p = support(possible,s,e,a,b)
    label = ('excluded_under_declared_screen' if not p['any_lag'] else
             'every_lag_has_known_support' if k['all_lags'] else 'unresolved')
    return dict(known=k, not_excluded=p, classification=label,
                bin_duration=e-s)


def oracle(rows, bin_, lags, include_unknown):
    # Independent direct overlap and interval-membership checks on all
    # critical lag/exit boundaries and their intervening midpoints.
    s,e=bin_; a,b=lags
    boundaries=sorted({s-b,e-a,*[max(s-b,min(e-a,x)) for l,r,_ in rows for x in (l,r)]})
    def allowed(t):
        state=next((v for l,r,v in rows if l<=t<r),'unknown')
        return state=='open' or (include_unknown and state=='unknown')
    def pieces(xs):
        return [(l,r,Fraction(l+r,2)) for l,r in zip(xs,xs[1:]) if l<r]
    # Check positive overlap for each critical lag and each open cell between.
    cuts=sorted({a,b,*[v for x in boundaries for v in (s-x,e-x) if a<=v<=b]})
    test_lags=set(map(Fraction,cuts))|{m for _,_,m in pieces(cuts)}
    def has_overlap(tau):
        lo,hi=Fraction(s)-tau,Fraction(e)-tau
        cuts=sorted({lo,hi,*[Fraction(x) for x in boundaries if lo<x<hi]})
        return any(allowed(m) for _,_,m in pieces(cuts))
    vals=[has_overlap(t) for t in test_lags]
    cuts=sorted({s,e,*[v for x in boundaries for v in (x+a,x+b) if s<v<e]})
    union=common=0
    for l,r,t in pieces(cuts):
        # At this exit instant, inspect all critical entry instants and
        # all open cells of its closed entry-time range.
        lo,hi=t-b,t-a
        es=sorted({lo,hi,*[Fraction(x) for x in boundaries if lo<x<hi]})
        pts=set(es)|{m for _,_,m in pieces(es)}
        v=[allowed(x) for x in pts]
        if any(v):union+=r-l
        if all(v):common+=r-l
    return dict(any_lag=any(vals),all_lags=all(vals),
                union_exit_duration=union,common_exit_duration=common)


def audit():
    # Quantifier reversal: every lag fits somewhere, no common exit instant.
    x=classify([(0,2,'open')],(0,4),(0,2))['known']
    assert x['all_lags'] and x['common_exit_duration']==0
    # Two open lag components touch at an unsupported isolated lag.
    x=classify([(0,1,'open'),(1,2,'closed'),(2,3,'open')],(3,4),(1,3))['known']
    assert x['any_lag'] and not x['all_lags']
    # Missing history must not become a known closed window.
    x=classify([(0,1,'closed')],(0,1),(1,2))
    assert x['classification']=='unresolved' and x['not_excluded']['all_lags']
    n=0
    for states in product(('open','closed','unknown'),repeat=5):
        rows=[(i,i+1,v) for i,v in enumerate(states)]
        for bin_ in ((-1,1),(1,3),(4,6)):
            for lags in ((0,0),(0,2),(1,3)):
                z=classify(rows,bin_,lags)
                for key,unknown in (('known',False),('not_excluded',True)):
                    q=oracle(rows,bin_,lags,unknown)
                    assert z[key]==q,(rows,bin_,lags,key,z[key],q)
                    n+=1
    return {'status':'OFFLINE_INTERVAL_SOFTWARE_TEST_ONLY','ternary_registries':243,
            'bin_lag_cases':2187,'independent_support_comparisons':n,
            'canonical_witnesses':3,'mismatches':0,'observed_response_rows':0,'biological_scores':0}

if __name__=='__main__':
    print(json.dumps(audit(),indent=2))
