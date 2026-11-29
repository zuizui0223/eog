"""Exploratory geometry-only snapshot pooling audit; no fish observations."""
import hashlib, io, json, math, re, stat, zipfile
from collections import Counter, defaultdict
from datetime import datetime
from pathlib import Path, PurePosixPath
import sys
import numpy as np
import networkx as nx
import shapefile
from pyproj import CRS
from scipy.spatial.distance import pdist

SHA = '3ffd464c3328aaf40ee07ae58941625618cf5b1836f938f7c58c5d4f5f5a5782'
SECTIONS = ('LR', 'MR', 'CR')
SCALES = (20, 40, 80)
ORIGINS = ((0, 0), (.5, .5))
EXPECTED = {'20060625','20080403','20080813','20090827','20110903','20120407','20120810','20121108','20121127','20121224','20130116','20130213','20130327','20130430','20130831','20140201','20140930','20150303','20150923','20160111','20160930','20170922','20171212','20180905','20190903','20200220','20200909','20210908','20220309','20220912'}
MISSING_CR = {'20080403','20120407','20121127','20130116','20130327','20130430','20140201','20140930'}


def load(path):
    raw = Path(path).read_bytes()
    assert hashlib.sha256(raw).hexdigest() == SHA and len(raw) <= 33554432
    data, sums, diffs = {}, [], []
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
            assert date not in data and len(labels) == len(set(labels))
            def member(ext): return z.read(names[stem + ext])
            assert CRS.from_wkt(member('.prj').decode('utf-8-sig').strip()).equals(CRS.from_epsg(6339), ignore_axis_order=True)
            by_section = defaultdict(list)
            lengths = defaultdict(list)
            with shapefile.Reader(shp=io.BytesIO(member('.shp')), shx=io.BytesIO(member('.shx')), dbf=io.BytesIO(member('.dbf'))) as reader:
                assert reader.shapeType == shapefile.POLYLINE
                assert [f[0] for f in reader.fields[1:]] == ['RiverReach','Length_m']
                count = 0
                for sr in reader.iterShapeRecords():
                    count += 1
                    d = sr.record.as_dict(); sec, length = d['RiverReach'], d['Length_m']
                    assert sec in labels and type(length) in (int,float) and math.isfinite(length) and length > 0
                    assert sr.shape.shapeType == shapefile.POLYLINE
                    xy = np.array(sr.shape.points, dtype=float)
                    assert xy.ndim == 2 and xy.shape[1] == 2 and np.isfinite(xy).all()
                    parts = [xy[a:b] for a,b in zip(list(sr.shape.parts), list(sr.shape.parts[1:])+[len(xy)])]
                    assert all(len(x)>=2 for x in parts)
                    actual = math.fsum(np.linalg.norm(np.diff(x,axis=0),axis=1).sum() for x in parts)
                    assert actual > 0
                    diffs.append(abs(actual-length))
                    by_section[sec].extend(parts); lengths[sec].append(length)
                assert count == len(reader) and set(by_section)==set(labels)
            data[date] = dict(by_section)
            for sec in sorted(labels):
                sums.append({'date':date,'section':sec,'features':len(lengths[sec]),'parts':len(by_section[sec]),'length_m':round(math.fsum(lengths[sec]),6)})
        qc = {'sha256':SHA, 'zip_bytes':len(raw), 'entries':len(infos), 'uncompressed_bytes':sum(i.file_size for i in infos), 'crc_valid':True, 'crs_epsg':6339, 'dates':len(data), 'features':sum(x['features'] for x in sums), 'parts':sum(x['parts'] for x in sums), 'feature_length_abs_difference_max_m':max(diffs), 'feature_length_abs_difference_median_m':float(np.median(diffs)), 'publisher_checksum_verified':False, 'date_section_summaries':sums}
    assert set(data)==EXPECTED
    assert {d for d,v in data.items() if 'CR' not in v} == MISSING_CR
    assert {d for d,v in data.items() if 'MR' not in v} == {'20080403'}
    assert all('LR' in v for v in data.values())
    return data,qc


def graph(parts, grid, origin):
    edges=set(); nodes=set(); off=np.array(origin)
    for part in parts:
        # Densify each segment separately; endpoint included only once.
        pts=[part[0]]
        for a,b in zip(part[:-1],part[1:]):
            k=max(1,math.ceil(math.hypot(*(b-a))/(grid/4)))
            pts.extend(a+(b-a)*t/k for t in range(1,k+1))
        cells=[tuple(map(int,c)) for c in np.floor(np.asarray(pts)/grid-off).astype('int64')]
        nodes.update(cells)
        for a,b in zip(cells[:-1],cells[1:]):
            if a!=b:
                assert max(abs(a[0]-b[0]),abs(a[1]-b[1])) <=1
                edges.add(tuple(sorted((a,b))))
    return nodes,edges


def network(nodes,edges,grid):
    g=nx.Graph();g.add_nodes_from(sorted(nodes));g.add_weighted_edges_from((a,b,grid*math.dist(a,b)) for a,b in sorted(edges));return g


def path(g,a,b):
    try:
        return nx.single_source_dijkstra(g,a,b)
    except nx.NetworkXNoPath:
        return None,[]


def anchors(nodes):
    pts=sorted(nodes)
    if len(pts)<2:return None
    # Farthest squared Euclidean pair, deterministic lexicographic tie.
    distances=pdist(np.array(pts,dtype=float),'sqeuclidean'); k=int(np.argmax(distances))
    m=len(pts);i=0
    while k>=m-i-1:k-=m-i-1;i+=1
    return pts[i],pts[i+1+k]


def compare(graphs,dates,a,b,grid):
    nodes=set().union(*(graphs[d][0] for d in dates));edges=set().union(*(graphs[d][1] for d in dates))
    g=network(nodes,edges,grid); u,p=path(g,a,b)
    lengths={d:path(network(*graphs[d],grid),a,b)[0] for d in dates}
    vals=[v for v in lengths.values() if v is not None]
    best=min(vals) if vals else None
    if best is not None: assert u is not None and u <= best+1e-7
    pe={tuple(sorted(e)) for e in zip(p[:-1],p[1:])}
    support=[d for d in dates if u is not None and pe <= graphs[d][1]]
    strict=best is not None and u is not None and u < best-1e-7
    only=best is None and u is not None
    if strict or only: assert not support
    return {'union_distance_m':u,'best_snapshot_distance_m':best,'snapshot_distances_m':lengths,'strict_shortcut':strict,'union_only_connectivity':only,'selected_union_path_dates':support,'shortcut_pct':100*(best-u)/best if strict else None}


def audit(pathname):
    data,qc=load(pathname)
    dates=sorted(d for d,v in data.items() if set(v)==set(SECTIONS));assert len(dates)==22
    panels=[]
    for sec in SECTIONS:
        for grid in SCALES:
            for origin in ORIGINS:
                graphs={d:graph(data[d][sec],grid,origin) for d in dates}
                common=set.intersection(*(graphs[d][0] for d in dates));ab=anchors(common)
                base={'section':sec,'grid_m':grid,'origin_fraction':origin,'common_cells':len(common),'dates':len(dates)}
                if ab is None:
                    panels.append({**base,'status':'UNRESOLVED_TOO_FEW_COMMON_CELLS'});continue
                a,b=ab
                primary=compare(graphs,dates,a,b,grid)
                pairs=[]
                for d,e in zip(dates,dates[1:]):
                    c=compare(graphs,[d,e],a,b,grid)
                    pairs.append({'dates':[d,e],**{k:v for k,v in c.items() if k!='snapshot_distances_m'}})
                panels.append({**base,'status':'EVALUATED','anchors':[a,b],'anchor_separation_m':grid*math.dist(a,b),**primary,'consecutive_pairs':pairs,'pair_shortcuts':sum(p['strict_shortcut'] for p in pairs),'pair_union_only':sum(p['union_only_connectivity'] for p in pairs)})
    return {'scope':'Geometry only, exploratory snapshot pooling; no fish or time-respecting movement claim; EOG-WF 3/31/3 unchanged','qc':qc,'complete_dates':dates,'panels':panels,'versions':{'python':sys.version.split()[0],'numpy':np.__version__,'networkx':nx.__version__,'pyshp':shapefile.__version__}}

if __name__=='__main__':
    print(json.dumps(audit(sys.argv[1]),indent=2,allow_nan=False))
