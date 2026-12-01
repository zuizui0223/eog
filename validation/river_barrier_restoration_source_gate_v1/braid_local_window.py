"""Conditional temporal-window sensitivity on the pinned Elwha geometry."""
import hashlib
import json
import math
import sys
from pathlib import Path
import numpy as np
import braid_mobility_capacity as cap

CAP_SHA = 'edb834c2639c229067232beba04dfddb0111f5064284bbcf2294c70a1f30d689'
CAP_RUNNER_SHA = '0de8ab057597e7b0707bec8a2a0de8ff60d9ea694660e0134c8dc9e60b59ee51'
R = (0.5, 0.0)
WINDOWS = (0, 10, 21)


def rates(m, w):
    if w > 0:
        return m / w
    return np.where(m == 0, 0., np.inf)


def prefix(mats, weights, start):
    x = np.full(mats[0].shape[0], np.inf)
    x[start] = 0.
    labels = [x]
    for m, w in zip(mats, weights, strict=True):
        x = np.maximum(x[:, None], rates(m, w)).min(axis=0)
        labels.append(x)
    return labels


def suffix(mats, weights, end):
    x = np.full(mats[-1].shape[1], np.inf)
    x[end] = 0.
    labels = [x]
    for m, w in zip(reversed(mats), reversed(weights), strict=True):
        x = np.maximum(rates(m, w), x[None, :]).min(axis=1)
        labels.append(x)
    return labels[::-1]


def perturb(m, f, b, w, total, r):
    q = (total - r*w) / (total - w)
    return float(np.maximum(np.maximum(f[:, None]/q, rates(m, r*w)), b[None, :]/q).min())


def close(a, b):
    return math.isclose(a, b, rel_tol=1e-12, abs_tol=1e-9)


def audit(zip_path, pool_path, order_path, cap_path):
    cap.self_test()
    for path, h in [(zip_path, cap.ZIP_SHA), (pool_path, cap.POOL_SHA), (order_path, cap.ORDER_SHA),
                    (cap_path, CAP_SHA), (cap.__file__, CAP_RUNNER_SHA), (cap.parent.__file__, cap.RUNNER_SHA)]:
        assert hashlib.sha256(Path(path).read_bytes()).hexdigest() == h
    pool = json.loads(Path(pool_path).read_bytes())
    ordered = json.loads(Path(order_path).read_bytes())
    prior = json.loads(Path(cap_path).read_bytes())
    data = cap.parent.load(zip_path)
    dates = pool['complete_dates']
    assert dates == ordered['dates'] == prior['dates']
    total, schemes = cap.schedules(dates)
    assert total == prior['total_days']
    weights = np.array(schemes['midpoint'])
    rows = []
    checks = dict(parent_brackets=0, no_perturbation=0, global_scaling=0,
                  full_dp_recomputation=0, independent_heap=0)
    for pi, p in enumerate(pool['panels']):
        sec, grid, origin = p['section'], p['grid_m'], p['origin_fraction']
        a, b = map(tuple, p['anchors'])
        graphs = [cap.parent.graph(data[d][sec], grid, origin) for d in dates]
        layers = [cap.Layer(g, grid) for g in graphs]
        transfer = cap.Transfer(layers, a, b)
        mats = transfer.mats
        for oi, (s, e, name) in enumerate(((a,b,'a_to_b'), (b,a,'b_to_a'))):
            si, ei = transfer.ends.index(s), transfer.ends.index(e)
            original = prior['results'][pi*8+oi*4:pi*8+oi*4+4]
            for j, (scheme, w) in enumerate(schemes.items()):
                old = original[j]
                assert (old['section'],old['grid_m'],old['origin_fraction'],old['orientation'],old['schedule']) == (sec,grid,origin,name,scheme)
                v = float(prefix(mats,w,si)[-1][ei])
                assert old['lower']-1e-7 <= v <= old['upper']+1e-7
                checks['parent_brackets'] += 1
            f = prefix(mats, weights, si)
            bwd = suffix(mats, weights, ei)
            v = float(f[-1][ei])
            assert close(v, bwd[0][si])
            for k in (0.5,2.):
                assert close(float(prefix(mats,weights*k,si)[-1][ei]),v/k)
                checks['global_scaling'] += 1
            vals = []
            for i, (m,w) in enumerate(zip(mats,weights,strict=True)):
                assert close(perturb(m,f[i],bwd[i+1],w,total,1.),v)
                checks['no_perturbation'] += 1
                for r in R:
                    x=perturb(m,f[i],bwd[i+1],w,total,r)
                    assert math.isfinite(x)
                    q=(total-r*w)/(total-w)
                    new=weights*q;new[i]=r*w
                    assert math.isclose(float(new.sum()),total,abs_tol=1e-8)
                    if i in WINDOWS:
                        assert close(x,float(prefix(mats,new,si)[-1][ei]))
                        checks['full_dp_recomputation'] += 1
                        if grid==80 and origin==[0,0]:
                            assert not cap.feasible(layers,new,s,e,max(0,x-1e-7),'heap_reach')
                            assert cap.feasible(layers,new,s,e,x+1e-7,'heap_reach')
                            checks['independent_heap'] += 2
                    vals.append(dict(date=dates[i],days=float(w),retained=r,capacity=x,relative_change=x/v-1))
            base=original[0]['pooled_m_per_day']
            D=original[0]['ordered_m_per_day']
            rows.append(dict(section=sec,grid_m=grid,origin_fraction=origin,orientation=name,
                             baseline=v,pooled=base,ordered=D,synchronization_ratio=v/D,
                             perturbations=vals))
        print('complete',sec,grid,origin,file=sys.stderr,flush=True)
    assert len(rows)==36 and checks==dict(parent_brackets=144,no_perturbation=792,global_scaling=72,full_dp_recomputation=216,independent_heap=72)
    return dict(scope='Conditional geometry only; hypothetical time allocation, not observed dispersal or change rate.',
                total_days=total,dates=dates,checks=checks,rows=rows)


def summarize(result):
    def mm(x):
        return [float(np.min(x)),float(np.median(x)),float(np.max(x))]
    rows=result['rows'];out={}
    for r in R:
        panels=[[p for p in x['perturbations'] if p['retained']==r] for x in rows]
        changes=[p['relative_change'] for ps in panels for p in ps]
        maxima=[max(p['relative_change'] for p in ps) for ps in panels]
        topdates={}
        for ps,m in zip(panels,maxima):
            for p in ps:
                if abs(p['relative_change']-m)<=1e-7:
                    topdates[p['date']]=topdates.get(p['date'],0)+1
        out[str(r)]=dict(n=len(changes),increases=sum(c>1e-7 for c in changes),decreases=sum(c< -1e-7 for c in changes),
                         unchanged=sum(abs(c)<=1e-7 for c in changes),relative_change_min_med_max=mm(changes),
                         worst_change_per_orientation_min_med_max=mm(maxima),
                         adverse_windows_per_orientation_min_med_max=mm([sum(p['relative_change']>1e-7 for p in ps) for ps in panels]),
                         orientations_any_increase=sum(m>1e-7 for m in maxima),maximizing_dates=topdates)
    feasible=[]
    for ratio in (1.25,1.5,2.):
        values=[[x['baseline'],*[p['capacity'] for p in x['perturbations']]] for x in rows]
        feasible.append(dict(ratio=ratio,possible=sum(min(v)<=ratio*x['pooled']+1e-9 for v,x in zip(values,rows)),
                             robust=sum(max(v)<=ratio*x['pooled']+1e-9 for v,x in zip(values,rows))))
    return dict(checks=result['checks'],perturbations=out,normalized_capacity=feasible,
                synchronization_ratio_min_med_max=mm([x['synchronization_ratio'] for x in rows]))


if __name__=='__main__':
    result=audit(*sys.argv[1:5])
    dest=Path(sys.argv[5]);dest.write_text(json.dumps(result,indent=2,allow_nan=False)+'\n')
    print(json.dumps(summarize(result),indent=2,allow_nan=False))
