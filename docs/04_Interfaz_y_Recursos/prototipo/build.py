import json,re
t=open('/tmp/ra/proto/template.html',encoding='utf-8').read()
ic=json.load(open('/tmp/ra/proto/icons.json'))
data=open('/tmp/ra/proto/data.json',encoding='utf-8').read().replace('<','\\u003c')
eng=open('/tmp/ra/proto/engine.js',encoding='utf-8').read()
t=t.replace('/*__ENGINE__*/',eng).replace('/*__DATA__*/',data).replace('/*__ICONS__*/',json.dumps(ic))
t=re.sub(r'__IC_([a-zA-Z-]+)__',lambda m: ic[m.group(1)],t)
open('/tmp/ra/proto/index.html','w',encoding='utf-8').write(t)
print(len(t))
