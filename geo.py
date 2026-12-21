import json
from osgeo import ogr
def read(f):
 data=json.load(open(f+'.json'))
 assert data['crs']['properties']['name'].endswith('25833')
 for x in data['features']:
  yield x['properties'],ogr.CreateGeometryFromJson(json.dumps(x['geometry']))
def rings(g):
 g=g.SimplifyPreserveTopology(14)
 return [[[round(x),round(y)] for x,y,*_ in r.GetPoints()] for poly in ([g] if g.GetGeometryName()=='POLYGON' else g) for r in poly]
def enrich(s):
 districts={}
 for p,g in read('bezirksgrenzen'):
  pt=g.PointOnSurface()
  districts[p['namgem']]=[rings(g),[round(pt.GetX()),round(pt.GetY())]]
 water=[rings(g) for p,g in read('e_gew_gewaesser_fl') if p['gewname'] in ['Spree','Havel','Dahme','Müggelspree','Landwehrkanal mit Flutgraben','Teltowkanal']]
 assert len(districts)==12 and water
 return s.replace('FONTS','').replace('GEOHERE',json.dumps([districts,water],separators=(',',':')))
