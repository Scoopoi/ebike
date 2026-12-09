import json,re
t=open('template.html').read()
t=t.replace('__SIM__',json.dumps(json.load(open('sim_results.json')),separators=(',',':'))).replace('__CHECKS__',json.dumps(json.load(open('geometry_pu.json'))['checks'],separators=(',',':'))).replace('__WH__',json.dumps(json.load(open('wheelie_results.json')),separators=(',',':')))
open('ebike-kit.html','w').write(t)
