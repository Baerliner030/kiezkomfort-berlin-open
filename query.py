import json,sys,subprocess,concurrent.futures
def query(q):
 try:
  a=json.loads(subprocess.check_output(['curl','-Ls','https://datenregister.berlin.de/api/3/action/package_'+('show?id=' if '-' in q else 'search?q=')+q]))['result']
  if 'results' in a:
   print([i['name'] for i in a['results']])
  else: print(q,a['license_title'],a['author'],[i['url'] for i in a['resources']][:4])
 except Exception as e: print(q,e)
list(concurrent.futures.ThreadPoolExecutor(8).map(query,sys.argv[1:]))
