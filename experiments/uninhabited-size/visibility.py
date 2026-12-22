#!/usr/bin/env python3
"""Side in pixels of a place on a Web Mercator map that fits the whole claimant (or holder) country. Run from the repository root;
reads TYR's GADM copy next to this repository. Areas: inputs/areas.csv and the register."""
import math,sqlite3,shapely,json,csv
g=sqlite3.connect('file:../track-your-regions/deployment/gadm_410.gpkg?mode=ro',uri=True)
import struct
def env(z):
    b=[1e9,-1e9,1e9,-1e9]
    for (x,) in g.execute("select substr(geom,1,40) from gadm_410 where GID_0=?",(z,)):
        x=bytes(x); 
        if (x[3]>>1)&7: v=struct.unpack('<4d',x[8:40]); b=[min(b[0],v[0]),max(b[1],v[1]),min(b[2],v[2]),max(b[3],v[3])]
    return b
box={'CHL':[-76,-66,-56,-17.4],'ARG':[-73.6,-53.6,-55.1,-21.8]}   # mainland, without Easter Island and the claims
merc=lambda la: 6378137*math.log(math.tan(math.pi/4+math.radians(la)/2))
def kmpx(z,lat,w,h):
    b=box.get(z) or env(z)
    if z in ('CHL','ARG'): b=[b[0],b[1],b[2],b[3]]
    r=max((b[1]-b[0])*111319.49/(w*.9),(merc(b[3])-merc(b[2]))/(h*.9))
    return r*math.cos(math.radians(lat))/1000
rows=[('Shaksgam',4577,36,['IND','CHN','PAK']),('Patagonian Ice Field',1409,-49.5,['CHL','ARG']),('Nelang',1085,31.3,['CHN','IND']),('Kaurik+Shipki',308,32.1,['CHN','IND']),('Doklam',269,27.3,['CHN','BTN']),('Barahoti',258,30.7,['CHN','IND']),('Wadi Halfa',210,22.1,['EGY','SDN']),('Danube pockets',100,45.6,['HRV','SRB']),('Susta',50,27.4,['IND','NPL']),('Noktundo',32,42.3,['KOR','RUS']),('Ukatny',14.9,46.2,['KAZ','RUS']),('Senkaku',7,25.7,['JPN','CHN']),('Navassa',5.4,18.4,['HTI','USA']),('Dokdo',.19,37.2,['KOR','JPN'])]
for n,a,la,cs in rows:
    print(n,a,*[f"{c}: desk {math.sqrt(a)/kmpx(c,la,1200,800):.1f}px phone {math.sqrt(a)/kmpx(c,la,390,650):.1f}px" for c in cs],sep=' | ')
for c,la in (('IND',30),('CHN',32),('ARG',-49),('CHL',-49)): print(c,'km2 for 5x5 px desktop',round((5*kmpx(c,la,1200,800))**2),'phone',round((5*kmpx(c,la,390,650))**2))
