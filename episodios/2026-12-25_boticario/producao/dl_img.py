import json,sys,subprocess,os
F=sys.argv[1]
S=dict(zip("fLzzXIpUUnUuyUqln2cy 8ZAyEn01V8YWToEXxfcx RQ0TA0a7P0M2sW9U0h2r gq9nCX4tIjZGmxOjHvDO CptgUpas5JNhYyzU3h5j txeGQDZfkwdbFtojc0Q0 y3EREWfE0plnBhjD2LqS C34y3UVa5f6ED9nHCEce D2hb8AkzZyIwttwEsliI ra4VQDmJBqRmyuu7Ynik b937flcgeLuaU3J4pNcy vHRPvYbqKV49ovOdTYi3 uIg3pSk8pIJyQtMzrAW3 wOcE9wbYBcs6pzfPeM1B".split(),
 "capa pilha farmacia capital caixa batedeira faltava vira silvio compra acqua aeroporto hoje final".split()))
d=json.load(open(F))
g2s={}
for g in d['generations']:
    pass
# media items carry generation_id; map via generation_links order? use content_url which contains session id
for m in d.get('media',[]):
    url=m['master_url']
    sess=[s for s in S if s in url]
    if not sess: continue
    name=S[sess[0]]
    if os.path.exists(f'img/{name}.png'): continue
    subprocess.run(['curl','-sS','-o',f'img/{name}.png',url],check=True)
    subprocess.run(['ffmpeg','-nostdin','-y','-loglevel','error','-i',f'img/{name}.png','-vf','scale=-1:2112:flags=lanczos,unsharp=5:5:0.4','-q:v','2',f'img/{name}.jpg'],check=True)
    print('ok',name,m.get('generation_id'))
