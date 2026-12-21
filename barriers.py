"""Run after bash streets.sh and bash get gewaesserkarte:e_gew_gewaesser_fl."""
import math,json
from osgeo import ogr
areas,places=json.loads(open('index.html').read().split('application/json">')[1].split('</script>')[0])
for key,filename,bridge,water in [('01100312','s-392100','Inselbrücke (Spreekanal)','Kupfergraben (Spreekanal)'),('02300417','s-393250','Hobrechtbrücke','Landwehrkanal mit Flutgraben')]:
 a=next(x for x in areas if x['id']==key)['pt']
 b=min((p['pt'] for p in places if not p['kind']),key=lambda p:math.dist(a,p))
 g=next(x for x in json.load(open(filename+'.json'))['features'] if x['properties']['strassenname']==bridge)
 w=next(x for x in json.load(open('e_gew_gewaesser_fl.json'))['features'] if x['properties']['gewname']==water)
 watergeom=ogr.CreateGeometryFromJson(json.dumps(w['geometry']))
 line=ogr.Geometry(ogr.wkbLineString)
 for point in [a,b]:line.AddPoint_2D(*point)
 assert line.Intersects(watergeom)
 assert ogr.CreateGeometryFromJson(json.dumps(g['geometry'])).Intersects(watergeom)
 # Northbound via Inselbrücke, southbound via Hobrechtbrücke
 i,j=g['geometry']['coordinates'][::-1]
 assert (j[1]-i[1])*(b[1]-a[1])>0
 lengths=[math.dist(a,i),g['properties']['laenge'],math.dist(j,b)]
 print(key,bridge,round(math.dist(a,b)),lengths,round(sum(lengths)))
