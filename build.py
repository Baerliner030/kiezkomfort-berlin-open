from geo import enrich
from osgeo import ogr
import re
import json,pathlib,datetime
def read(name):
 f=json.load(open(name+'.json'))
 assert f['crs']['properties']['name'].endswith('25833')
 for row in f['features']:
  yield row['properties'],ogr.CreateGeometryFromJson(json.dumps(row['geometry']))
def xy(g):return [round(g.GetX()),round(g.GetY())]
def rings(g):
 g=g.SimplifyPreserveTopology(16)
 return [[[round(x),round(y)] for x,y,*_ in ring.GetPoints()] for poly in ([g] if g.GetGeometryName()=='POLYGON' else g) for ring in poly]
areas=[]
places=[]
for p,g in read('z_gesamt_umwelt2023'):
 areas.append(dict(id=p['plr_id'],name=p['plr_name'],heat=p['bioklima'],noise=p['laerm'],green=p['gruenvers'],pt=xy(g.PointOnSurface()),shape=rings(g)))
for p,g in read('kuehle_raeume'):
 hours=p['oeffnungszeiten'].strip()
 safe=bool(re.fullmatch(r'(?:(?:Mo|Di|Mi|Do|Fr|Sa|So|Uhr|Geöffnet)|[0-9 .,:;/–—&()\n-])+',hours)) and not re.search(r'\d{5}',hours)
 places.append(dict(kind=0,hours=hours if safe else None,name=p['kuehle_raeume'],info=p['adresse'],access=p['rollstuhlgerechter_zugang'],pt=xy(g)))
for p,g in read('trinkwasserbrunnen'):
 places.append(dict(kind=1,name=p['standort'] or p['bezirk'],info='Brunnen '+str(p['nummer'])+' · Mai bis Oktober · '+(p['einschraenkungen'] or 'Betrieb vor Ort prüfen'),pt=xy(g)))
for p,g in read('b_ruhigegeb2024_ruef'):
 places.append(dict(kind=2,name=p['gebietsname'],info='Ruhe- und Erholungsfläche 2024 · Innenpunkt, kein Eingang. Zugang und Ruhe vor Ort offen.',pt=xy(g.PointOnSurface()),shape=rings(g)))
assert len(areas)==542 and len(places)==432
districts=list(read('bezirksgrenzen'))
assert len(districts)==12
for a in areas:
 point=ogr.Geometry(ogr.wkbPoint)
 point.AddPoint_2D(*a['pt'])
 match=[p for p,g in districts if g.Contains(point)]
 assert len(match)==1 and match[0]['gem'][-2:]==a['id'][:2],a['id']
 a['district']=match[0]['namgem']
pathlib.Path('index.html').write_text(enrich(open('template.html').read()).replace('DATAHERE',json.dumps([areas,places],ensure_ascii=False,separators=(',',':')).replace('<','\\u003c')).replace('DATEHERE',datetime.date.today().isoformat()))
