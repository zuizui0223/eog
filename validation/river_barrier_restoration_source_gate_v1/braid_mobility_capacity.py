"""Finite distance-budget reachability on observed Elwha snapshots; not fish movement."""
import hashlib,json,math,sys
from datetime import datetime
from heapq import heapify,heappop,heappush
from pathlib import Path
import numpy as np
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import dijkstra
import braid_ordered_snapshot as parent

ZIP_SHA='3ffd464c3328aaf40ee07ae58941625618cf5b1836f938f7c58c5d4f5f5a5782'
POOL_SHA='2915c718303a8b84900c2d9fb5161658acff0dad7b996d18cff7a453e4a379f9'
ORDER_SHA='599f7f7d84036895487a80cd48f6139004da2dfa8ef912d6fc19b06044e26d7d'
RUNNER_SHA='40b95c53f31f1a938d6a80cfe01b5491024eaa3a2015f9888eddc51a3d0e5e05'
RATIOS=(1.,1.25,1.5,2.,3.,4.)
EPS=1e-9

def digest(raw):
    return hashlib.sha256(raw).hexdigest()

def schedules(dates):
    times=[datetime.strptime(d,'%Y%m%d') for d in dates]
    gaps=[(b-a).days for a,b in zip(times,times[1:])]
    assert all(d>0 for d in gaps)
    total=sum(gaps)
    left=[*gaps,0.];right=[0.,*gaps]
    out=dict(midpoint=[(a+b)/2 for a,b in zip(left,right)],left=left,right=right,uniform=[total/len(dates)]*len(dates))
    assert all(math.isclose(sum(w),total,abs_tol=1e-8) for w in out.values())
    return total,out

class Layer:
    def __init__(self,g,grid):
        nodes,edges=g
        self.nodes=sorted(nodes);self.ids={v:i for i,v in enumerate(self.nodes)}
        self.adj=parent.adj(g,grid)
        rows=[];cols=[];weights=[]
        for u,v in sorted(edges):
            i,j=self.ids[u],self.ids[v];w=grid*math.dist(u,v)
            rows.extend((i,j));cols.extend((j,i));weights.extend((w,w))
        self.mat=coo_matrix((weights,(rows,cols)),shape=(len(nodes),len(nodes))).tocsr()
    def scipy_reach(self,sources,budget):
        ids=[self.ids[x] for x in sorted(sources) if x in self.ids]
        if not ids:return set()
        d=dijkstra(self.mat,indices=ids,directed=True,min_only=True,limit=budget+EPS)
        return {self.nodes[i] for i in np.flatnonzero(np.isfinite(d))}
    def heap_reach(self,sources,budget):
        d={v:0. for v in sources if v in self.adj}
        q=[(0.,v) for v in d];heapify(q)
        while q:
            x,v=heappop(q)
            if x!=d[v]:continue
            for u,w in self.adj[v]:
                y=x+w
                if y<=budget+EPS and y<d.get(u,math.inf):
                    d[u]=y;heappush(q,(y,u))
        return set(d)

class Transfer:
    """Cache distances only between allowable consecutive-layer transfer nodes."""
    def __init__(self,layers,a,b):
        ends=sorted((a,b))
        boundaries=[ends]+[sorted(set(x.ids)&set(y.ids)) for x,y in zip(layers,layers[1:])]+[ends]
        self.mats=[];self.ends=ends
        for layer,src,dst in zip(layers,boundaries,boundaries[1:]):
            ix=[layer.ids[v] for v in src];jx=[layer.ids[v] for v in dst]
            self.mats.append(dijkstra(layer.mat,indices=ix,directed=True)[:,jx])
    def feasible(self,weights,start,end,v):
        reached=np.array([x==start for x in self.ends])
        for m,w in zip(self.mats,weights):
            if not reached.any():return False
            reached=(m[reached].min(axis=0)<=v*w+EPS)
        return bool(reached[self.ends.index(end)])

def feasible(layers,weights,start,end,v,method='scipy_reach'):
    reached={start}
    for layer,w in zip(layers,weights):
        reached=getattr(layer,method)(reached,v*w)
        if not reached:return False
    return end in reached

def threshold(layers,transfer,weights,start,end,singles,base):
    low=0.
    high=2*max(d/w for d,w in zip(singles,weights) if w>0 and math.isfinite(d))
    def f(v,method='cached_scipy'):
        return transfer.feasible(weights,start,end,v) if method=='cached_scipy' else feasible(layers,weights,start,end,v,method)
    assert not f(low) and f(high)
    steps=0
    while high-low>base*1e-5 and steps<60:
        m=(low+high)/2
        if f(m):high=m
        else:low=m
        steps+=1
    assert high-low<=base*1e-5
    assert not f(low) and f(high) and not f(low,'heap_reach') and f(high,'heap_reach')
    flags=[]
    for r in RATIOS:
        z=f(base*r)
        assert z==f(base*r,'heap_reach')
        flags.append(z)
    assert flags==sorted(flags)
    return dict(lower=low,upper=high,midpoint=(low+high)/2,iterations=steps,ratio_feasible=flags)

def self_test():
    a,b,c=(0,0),(1,0),(2,0)
    l1=Layer(({a,b,c},{(a,b)}),10)
    l2=Layer(({a,b,c},{(b,c)}),10)
    t=Transfer([l1,l2],a,c)
    assert t.feasible([1,1],a,c,10) and not t.feasible([1,1],a,c,9.9) and not t.feasible([1,1],c,a,100)
    for method in ('scipy_reach','heap_reach'):
        assert feasible([l1,l2],[1,1],a,c,10,method)
        assert not feasible([l1,l2],[1,1],a,c,9.9,method)
        assert not feasible([l1,l2],[1,1],c,a,100,method)
        assert not feasible([l1,l2],[0,2],a,c,100,method)
        disconnected=Layer(({c},set()),10)
        assert not feasible([l1,disconnected],[1,1],a,c,100,method)

def audit(zip_path,pool_path,ordered_path):
    self_test()
    assert digest(Path(parent.__file__).read_bytes())==RUNNER_SHA
    for f,h in ((zip_path,ZIP_SHA),(pool_path,POOL_SHA),(ordered_path,ORDER_SHA)):
        assert digest(Path(f).read_bytes())==h
    pool=json.loads(Path(pool_path).read_bytes());ordered=json.loads(Path(ordered_path).read_bytes())
    data=parent.load(zip_path);dates=pool['complete_dates']
    assert dates==ordered['dates']==sorted(d for d,v in data.items() if set(v)=={'LR','MR','CR'})
    total,schemes=schedules(dates)
    results=[];parent_checks=0
    for p,o in zip(pool['panels'],ordered['panels'],strict=True):
        sec,grid,origin=p['section'],p['grid_m'],p['origin_fraction'];a,b=map(tuple,p['anchors'])
        assert (sec,grid,origin,p['anchors'])==(o['section'],o['grid_m'],o['origin_fraction'],o['anchors'])
        graphs=[parent.graph(data[d][sec],grid,origin) for d in dates]
        layers=[Layer(g,grid) for g in graphs];adjs=[l.adj for l in layers]
        assert all({a,b}<=g[0] for g in graphs)
        singles=[parent.spread(g,{a:0.})[b] for g in adjs]
        for d,x in zip(dates,singles):parent.check_parent(x,p['snapshot_distances_m'][d]);parent_checks+=1
        U=parent.spread(parent.adj(parent.union_graph(graphs),grid),{a:0.})[b];S=min(singles)
        parent.check_parent(U,p['union_distance_m']);parent.check_parent(S,p['best_snapshot_distance_m']);parent_checks+=2
        base=U/total
        transfer=Transfer(layers,a,b)
        for name,start,end,old in zip(('a_to_b','b_to_a'),(a,b),(b,a),o['orientations']):
            D=parent.ordered(adjs,start,end);parent.check_parent(D,old['ordered_distance_m']);parent_checks+=1
            for scheme,weights in schemes.items():
                z=threshold(layers,transfer,weights,start,end,singles,base)
                assert z['upper']+1e-8>=D/total>=U/total-1e-8
                results.append(dict(section=sec,grid_m=grid,origin_fraction=origin,orientation=name,schedule=scheme,pooled_m_per_day=base,ordered_m_per_day=D/total,static_single_m_per_day=S/total,**z))
        print('panel complete',sec,grid,origin,file=sys.stderr,flush=True)
    assert len(results)==144 and parent_checks==468
    return dict(scope='Conditional geometry capacity only; no fish or measured temporal persistence.',input_sha256=ZIP_SHA,pooling_sha256=POOL_SHA,ordered_sha256=ORDER_SHA,dates=dates,total_days=total,schedules_days=schemes,ratios=RATIOS,results=results,checks=dict(parent_distances=parent_checks,independent_endpoint_and_ratio_decisions=len(results)*(2+len(RATIOS)),mismatches=0),versions=dict(python=sys.version.split()[0],numpy=np.__version__))

if __name__=='__main__':
    print(json.dumps(audit(*sys.argv[1:4]),indent=2,allow_nan=False))
