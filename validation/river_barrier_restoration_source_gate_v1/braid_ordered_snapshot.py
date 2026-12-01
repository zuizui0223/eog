"""Geometry-only chronology audit of the SHA-pinned Elwha braid archive."""
from collections import defaultdict
from datetime import datetime
from heapq import heappop, heappush
from pathlib import Path, PurePosixPath
import hashlib, io, json, math, re, sys, zipfile, stat
import numpy as np
import shapefile
from pyproj import CRS
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import dijkstra

ZIP_SHA = '3ffd464c3328aaf40ee07ae58941625618cf5b1836f938f7c58c5d4f5f5a5782'
PARENT_SHA = '2915c718303a8b84900c2d9fb5161658acff0dad7b996d18cff7a453e4a379f9'
TOL = 1e-7


def digest(raw):
    return hashlib.sha256(raw).hexdigest()


def load(path):
    raw = Path(path).read_bytes()
    assert digest(raw) == ZIP_SHA and len(raw) <= 33554432
    data = {}
    with zipfile.ZipFile(io.BytesIO(raw)) as z:
        infos = z.infolist()
        assert len(infos) <= 500 and sum(i.file_size for i in infos) <= 134217728
        assert len({i.filename.casefold() for i in infos}) == len(infos)
        for i in infos:
            p = PurePosixPath(i.filename)
            assert not p.is_absolute() and '..' not in p.parts and '\\' not in i.filename
            assert not stat.S_ISLNK(i.external_attr >> 16) and not i.flag_bits & 1
        assert z.testzip() is None
        names = {i.filename.casefold(): i.filename for i in infos if not i.is_dir()}
        for n in sorted(n for n in names if n.endswith('.shp')):
            stem = n[:-4]
            m = re.fullmatch(r'elwha_braids_(\d{8})_((?:lr|mr|cr)(?:_(?:lr|mr|cr))*)', PurePosixPath(stem).name)
            assert m
            date, labels = m[1], m[2].upper().split('_')
            datetime.strptime(date, '%Y%m%d')
            assert date not in data and len(labels)==len(set(labels))
            def member(ext): return z.read(names[stem + ext])
            assert CRS.from_wkt(member('.prj').decode('utf-8-sig').strip()).equals(CRS.from_epsg(6339), ignore_axis_order=True)
            by_section = defaultdict(list)
            with shapefile.Reader(shp=io.BytesIO(member('.shp')),shx=io.BytesIO(member('.shx')),dbf=io.BytesIO(member('.dbf'))) as reader:
                assert reader.shapeType == shapefile.POLYLINE
                assert [f[0] for f in reader.fields[1:]] == ['RiverReach','Length_m']
                count = 0
                for sr in reader.iterShapeRecords():
                    count += 1
                    d=sr.record.as_dict(); sec,length=d['RiverReach'],d['Length_m']
                    assert sec in labels and math.isfinite(length) and length>0
                    xy=np.array(sr.shape.points,dtype=float)
                    assert sr.shape.shapeType==shapefile.POLYLINE and xy.ndim==2 and xy.shape[1]==2 and np.isfinite(xy).all()
                    parts=[xy[a:b] for a,b in zip(list(sr.shape.parts),list(sr.shape.parts[1:])+[len(xy)])]
                    assert all(len(x)>=2 for x in parts)
                    by_section[sec].extend(parts)
                assert count==len(reader) and set(by_section)==set(labels)
            data[date]=dict(by_section)
    assert len(data)==30
    return data


def graph(parts,grid,origin):
    nodes=set();edges=set();off=np.array(origin)
    for part in parts:
        pts=[part[0]]
        for a,b in zip(part[:-1],part[1:]):
            k=max(1,math.ceil(math.hypot(*(b-a))/(grid/4)))
            pts.extend(a+(b-a)*t/k for t in range(1,k+1))
        cells=[tuple(map(int,c)) for c in np.floor(np.asarray(pts)/grid-off).astype('int64')]
        nodes.update(cells)
        for a,b in zip(cells[:-1],cells[1:]):
            if a!=b:
                assert max(abs(a[0]-b[0]),abs(a[1]-b[1]))<=1
                edges.add(tuple(sorted((a,b))))
    return nodes,edges


def adj(graph,grid):
    nodes,edges=graph; a={v:[] for v in nodes}
    for u,v in sorted(edges):
        w=grid*math.dist(u,v)
        a[u].append((v,w)); a[v].append((u,w))
    return a


def spread(a, initial):
    d=dict(initial); q=[(x,v) for v,x in d.items()]
    from heapq import heapify
    heapify(q)
    while q:
        x,v=heappop(q)
        if x!=d[v]: continue
        for w,c in a[v]:
            y=x+c
            if y<d.get(w,math.inf):
                d[w]=y;heappush(q,(y,w))
    return d


def union_graph(graphs):
    return set.union(*(g[0] for g in graphs)),set.union(*(g[1] for g in graphs))


def ordered(adjs,start,end):
    d={start:0.}
    for a in adjs:
        d=spread(a,{v:x for v,x in d.items() if v in a})
    return d.get(end,math.inf)


def layered_oracle(graphs,start,end,grid):
    # Explicit time-expanded graph, independent of heap propagation.
    ids={}; i=0
    for t,(nodes,_) in enumerate(graphs):
        for v in sorted(nodes): ids[t,v]=i;i+=1
    rows=[];cols=[];weights=[]
    for t,(nodes,edges) in enumerate(graphs):
        for a,b in sorted(edges):
            u,v=ids[t,a],ids[t,b];w=grid*math.dist(a,b)
            rows.extend((u,v));cols.extend((v,u));weights.extend((w,w))
        if t+1<len(graphs):
            for v in sorted(nodes & graphs[t+1][0]):
                rows.append(ids[t,v]);cols.append(ids[t+1,v]);weights.append(0.)
    mat=coo_matrix((weights,(rows,cols)),shape=(i,i)).tocsr()
    # Explicit stored zero entries are valid zero-distance arcs in scipy.sparse.csgraph.
    d=dijkstra(mat,directed=True,indices=[ids[0,start],ids[0,end]])
    return float(d[0,ids[len(graphs)-1,end]]),float(d[1,ids[len(graphs)-1,start]])


def close(a,b):
    return (math.isinf(a) and math.isinf(b)) or math.isclose(a,b,abs_tol=TOL,rel_tol=0)


def check_parent(a,b):
    assert b is not None and close(a,b),(a,b)


def compare(graphs,adjs,grid,a,b,U,S):
    d1=ordered(adjs,a,b);d2=ordered(adjs,b,a)
    o1,o2=layered_oracle(graphs,a,b,grid)
    assert close(d1,o1) and close(d2,o2),(d1,d2,o1,o2)
    vals=[]
    for name,D in [('a_to_b',d1),('b_to_a',d2)]:
        assert U-TOL<=D<=S+TOL,(U,D,S)
        vals.append({'orientation':name,'ordered_distance_m':D,'pooled_distance_m':U,'best_snapshot_distance_m':S,
                     'strict_order_penalty':D>U+TOL,'strict_temporal_gain':D<S-TOL,
                     'penalty_pct_of_pooled':100*(D-U)/U,
                     'fraction_pooled_shortcut_removed':(D-U)/(S-U) if S-U>TOL else None})
    return {'orientations':vals,'orientation_difference_m':abs(d1-d2),'asymmetric':abs(d1-d2)>TOL}


def audit(zip_path,parent_path):
    raw=Path(parent_path).read_bytes();assert digest(raw)==PARENT_SHA
    parent=json.loads(raw); data=load(zip_path)
    dates=parent['complete_dates']; assert dates==sorted(d for d,v in data.items() if set(v)=={'LR','MR','CR'}) and len(dates)==22
    panels=[]; parent_checks=0;oracle_checks=0
    for p in parent['panels']:
        assert p['status']=='EVALUATED'
        sec,grid,origin=p['section'],p['grid_m'],p['origin_fraction'];a,b=map(tuple,p['anchors'])
        graphs=[graph(data[d][sec],grid,origin) for d in dates]
        adjs=[adj(g,grid) for g in graphs]
        common=set.intersection(*(g[0] for g in graphs));assert len(common)==p['common_cells'] and {a,b}<=common
        singles=[]
        for d,g in zip(dates,adjs):
            dist=spread(g,{a:0.}).get(b,math.inf);check_parent(dist,p['snapshot_distances_m'][d]);singles.append(dist);parent_checks+=1
        U=spread(adj(union_graph(graphs),grid),{a:0.})[b];S=min(singles)
        check_parent(U,p['union_distance_m']);check_parent(S,p['best_snapshot_distance_m']);parent_checks+=2
        full=compare(graphs,adjs,grid,a,b,U,S);oracle_checks+=2
        pairs=[]
        for i,old in enumerate(p['consecutive_pairs']):
            ds=dates[i:i+2];assert ds==old['dates']
            gs=graphs[i:i+2];aa=adjs[i:i+2]
            u=spread(adj(union_graph(gs),grid),{a:0.})[b];s=min(singles[i:i+2])
            check_parent(u,old['union_distance_m']);check_parent(s,old['best_snapshot_distance_m']);parent_checks+=2
            c=compare(gs,aa,grid,a,b,u,s);oracle_checks+=2
            gap=(datetime.strptime(ds[1],'%Y%m%d')-datetime.strptime(ds[0],'%Y%m%d')).days
            pairs.append({'dates':ds,'gap_days':gap,**c})
        panels.append({'section':sec,'grid_m':grid,'origin_fraction':origin,'anchors':[a,b],**full,'pairs':pairs})
        print(f'checked {sec} {grid} {origin}: {[(round(v["ordered_distance_m"],2),round(v["fraction_pooled_shortcut_removed"],3)) for v in full["orientations"]]}',file=sys.stderr)
    assert len(panels)==18 and oracle_checks==792 and parent_checks==1188
    return {'scope':'Exploratory physical geometry; no fish response, movement calibration or new EOG-WF endpoint.', 'input_sha256':ZIP_SHA,'parent_receipt_sha256':PARENT_SHA,'dates':dates,'panels':panels,'checks':{'parent_distances':parent_checks,'ordered_layered_oracle':oracle_checks,'mismatches':0},'versions':{'python':sys.version.split()[0],'numpy':np.__version__,'pyshp':shapefile.__version__}}

if __name__=='__main__':
    print(json.dumps(audit(sys.argv[1],sys.argv[2]),indent=2,allow_nan=False))
