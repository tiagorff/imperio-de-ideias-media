import json,sys,subprocess,os
F=sys.argv[1]
S=dict(zip("oBns6oMLrcK2Xy9bxtCY uaR6Jnljmrlpdf8wqL1A Y6z6qa6laK0fCpwCWopL 9ICBXqwoLedsBtlme2uK fU6adwAPOzpPXuPIcIy6 C5MWdw7ZLzt7gNmSXZFz 2VDWOYDdrzJmde5sH6Mw Ahc2KfcYLky99OGZUyMm AEGInQLlsueKOnFo5I98 R91BmRCITGDvQMhizFgp mQpEONjWrNeTuX3kGGdN WJhcoIeYLYG21EAE4OQN 23nCdGVD9O3oRvSNBaR8".split(),
 "capa pergunta astron empregos liquidacao eta pecas zurique nome segundo milhoes grupo final".split()))
d=json.load(open(F))
for m in d.get('media',[]):
    url=m['master_url']; sess=[s for s in S if s in url]
    if not sess: continue
    name=S[sess[0]]
    if os.path.exists(f'img/{name}.png'): continue
    subprocess.run(['curl','-sS','-o',f'img/{name}.png',url],check=True)
    subprocess.run(['ffmpeg','-nostdin','-y','-loglevel','error','-i',f'img/{name}.png','-vf','scale=-1:2112:flags=lanczos,unsharp=5:5:0.4','-q:v','2',f'img/{name}.jpg'],check=True)
    print('ok',name)
