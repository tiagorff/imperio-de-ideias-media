import json,sys,subprocess,os
F=sys.argv[1]
S=dict(zip("Hkftn0f4TonKCEpQltEv Lq895cdl9QUBN1GpvxP4 4HyFbdy6NWLoUuzY8ziZ FoIXircxtXLpYuNC7UJx rOIjN0Dayk7fz2M1TtB2 YyzbskToPBrpx4Sj4aJR LekYdRrN5j5Nbq3qCOGK epc56riQyDuMjBwKud7y NAi3P55oxJEwKYF5NaSl cLUbbAuyfaYoAjy70U5m XElfFawvdynEWm9QeFAy KsKwmnjUvu4P1DLpmbAm USntQRj7u3vQSWBpbAii".split(),
 "capa pergunta estatal bandeirante falencia jato sucesso oferta pandemia arbitragem pagamento decolagem final".split()))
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
