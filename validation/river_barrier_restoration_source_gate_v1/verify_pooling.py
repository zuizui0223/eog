import sys,json,math
from pathlib import Path
import numpy as np
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import dijkstra
import braid_snapshot_pooling as m
old=m.path
checks=0

def checked(g,a,b):
    global checks
    dist,route=old(g,a,b)
    ns=list(g.nodes); ids={x:i for i,x in enumerate(ns)}
    r=[];c=[];v=[]
    for u,w,d in g.edges(data=True):
        r.extend([ids[u],ids[w]]);c.extend([ids[w],ids[u]]);v.extend([d['weight'],d['weight']])
    mat=coo_matrix((v,(r,c)),shape=(len(ns),len(ns))).tocsr()
    d=float(dijkstra(mat,directed=True,indices=ids[a])[ids[b]])
    assert (dist is None and math.isinf(d)) or (dist is not None and math.isclose(dist,d,rel_tol=1e-12,abs_tol=1e-7)),(dist,d)
    checks+=1
    return dist,route
m.path=checked
actual=m.audit(sys.argv[1]);expected=json.loads(Path(sys.argv[2]).read_text());assert json.loads(json.dumps(actual))==expected
print(json.dumps({'shortest_path_oracle_checks':checks,'mismatches':0,'full_replay_equal':True,'scope':'same discretized graph, independent SciPy shortest-path algorithm'},indent=2))
