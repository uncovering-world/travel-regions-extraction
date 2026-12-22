#!/usr/bin/env python3
"""Catalogue points in or near each place: GADM or Natural Earth outline where known, else a circle of the same area plus 1 km
around the place's Wikidata point. Argument: a TSV of id, name, lon, lat exported from TYR (not committed). Needs shapely, pyproj."""
import sys
import csv,json,math,sqlite3,shapely
from pyproj import Geod
G=Geod(ellps='WGS84')
rd=lambda p,**k:list(csv.DictReader(open(p),**k))
P={r['id']:r for r in rd('experiments/release-draft/inputs/place_points.csv')} if 'id' in rd('experiments/release-draft/inputs/place_points.csv')[0] else None
if P is None:
    x=rd('experiments/release-draft/inputs/place_points.csv'); k=list(x[0]); P={r[k[0]]:r for r in x}
C=[l.rstrip('\n').split('\t') for l in open(sys.argv[1])]
C=[(c[0],c[1],float(c[2]),float(c[3])) for c in C]
g=sqlite3.connect('file:../track-your-regions/deployment/gadm_410.gpkg?mode=ro',uri=True)
def gp(b): return shapely.from_wkb(bytes(b[8+{0:0,1:32,2:48,3:48,4:64}[(b[3]>>1)&7]:]))
ga=lambda z: shapely.union_all([gp(r[0]).buffer(1e-6) for r in g.execute("select geom from gadm_410 where GID_0=?",(z,))])
ne={f['properties']['NE_ID']:shapely.from_geojson(json.dumps(f['geometry'])) for f in json.load(open('experiments/stage1-world-draft/cache/ne_10m_admin_0_disputed_areas.geojson'))['features']}
shp={('shaksgam',''):ga('Z02'),('southern-patagonian-ice-field',''):ne[1729635141],('india-china-middle-sector','Nelang'):ga('Z09'),('india-china-middle-sector','Kaurik and Shipki'):ga('Z04'),('india-china-middle-sector','Barahoti and Lapthal'):ga('Z05')}
pts=shapely.points([(c[2],c[3]) for c in C]); tree=shapely.STRtree(pts)
for r in rd('experiments/uninhabited-size/outputs/places.csv'):
    if r['residents']=='yes' or r['claimed']!='yes': continue
    a=float(r['area_km2'] or 0); s=shp.get((r['area_id'],r['part'])); p=P.get(r['area_id'])
    if s is not None:
        ins=[C[i][1] for i in tree.query(s,'contains')]; c=s.representative_point(); lon,lat=c.x,c.y
        near=min((shapely.distance(s,pts[i])*111,C[i][1]) for i in range(len(C)) if abs(C[i][2]-lon)<3 and abs(C[i][3]-lat)<3) if any(abs(c[2]-lon)<3 and abs(c[3]-lat)<3 for c in C) else None
    elif p and p.get('lon'):
        lon,lat=float(p['lon']),float(p['lat']); d=sorted((G.inv(lon,lat,c[2],c[3])[2]/1000,c[1]) for c in C if abs(c[3]-lat)<2)[:2]
        rad=math.sqrt(a/math.pi)+1; ins=[n for k,n in d if k<=rad]; near=d[0] if d else None
    else: print(r['area_id'],'no point'); continue
    # first web-map zoom at which the place is at least 8 px across
    z=next((z for z in range(0,19) if a and math.sqrt(a)*1000/(156543*math.cos(math.radians(lat))/2**z)>=8),None)
    print('|'.join(map(str,[r['area_id'],r['part'],r['kind'][:10],a or '?',r['residents'],r['outline'],'z',z,'inside',ins,'near',near and (round(near[0],1),near[1])])))
