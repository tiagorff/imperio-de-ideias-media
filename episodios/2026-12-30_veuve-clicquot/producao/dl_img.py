import json,sys,subprocess,os
F=sys.argv[1]
S=dict(zip("5PffJNXOsup48ya4PDhD RDdKtAflOvXtRJ0bR8fI guuCVGwlhdrWpCvIsXwL cLsEwFQV0IpjlTLkp4h4 soKtc8kSPas2CR2QFoLZ 8eF4oo8FrGNb9EkbjEIo 1lPxz8MHgPsaJODPGsdZ uV3GQIFPUtF2h552UEXs eYmPOv3iFqL9kzRfPBjk 1elqr8RZLjLXYgGqLDtR SkRixY9YsGeoYgF2pO33 BAhdqxIiYY2ZlXs3L53M".split(),
 "capa segredo viuva sogro lei guerra russia turvo mesa garrafas grandedama final".split()))
os.makedirs('png_orig',exist_ok=True)
d=json.load(open(F))
for m in d.get('media',[]):
    url=m['master_url']; sess=[s for s in S if s in url]
    if not sess: continue
    name=S[sess[0]]
    if os.path.exists(f'img/{name}.jpg'): continue
    subprocess.run(['curl','-sS','-o',f'png_orig/{name}.png',url],check=True)
    subprocess.run(['ffmpeg','-nostdin','-y','-loglevel','error','-i',f'png_orig/{name}.png','-vf','scale=-1:2112:flags=lanczos,unsharp=5:5:0.4','-q:v','2',f'img/{name}.jpg'],check=True)
    print('ok',name)
