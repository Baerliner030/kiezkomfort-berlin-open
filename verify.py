"""Run python verify.py [previous.html] for independent snapshot checks."""
import sys,json,math
from pathlib import Path
def snapshot(path):
 return json.loads(Path(path).read_text().split('application/json">')[1].split('</script>')[0])
areas,places=snapshot('index.html')
if len(sys.argv)>1:assert snapshot(sys.argv[1])==[areas,places]
rooms=[p for p in places if p['kind']==0]
distances={a['id']:min(math.dist(a['pt'],b['pt']) for b in rooms) for a in areas if a['heat']=='hoch'}
assert (len(areas),len(distances),len(rooms))==(542,121,140)
assert [sum(d>r for d in distances.values()) for r in [300,500,1000]]==[107,89,50]
assert round(distances['01100101'])==1157 and round(max(distances.values()))==3757
print('PASS',len(areas),len(distances),len(rooms),distances['01100101'])
