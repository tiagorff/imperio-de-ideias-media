import json,sys,subprocess,os
F=sys.argv[1]
S=dict(zip("DcfTFcSZiKDvZflVCPr4 8BSSgwhe1tpTW2FldGr3 OEOa3vJBEXHIgs88QRJ8 mE7JaaDacquLmcHZqsSk EseLB59CEVxIctqGGIGi xm8pcASc08kWaYFqNCEZ e2nswpy7Fj14nQ0CautJ 6ikYAczkLQ8rWFF611r9 EKs8rb2XWSqXnheFdtSb pJ5UMZICq4kdMCZoDus7 vGBeLWkgS3h15w2IaCYf Wirf20XLA7rLb1m5jo6Y 7ozCrnTF2kxkDIL1VAIm".split(),
 "capa pergunta tupper tampa detroit truque equipe lojas revista demite resposta venda final".split()))
d=json.load(open(F))
for m in d.get('media',[]):
    url=m['master_url']; sess=[s for s in S if s in url]
    if not sess: continue
    n=S[sess[0]]
    if os.path.exists(f'vid/{n}.mp4'): continue
    subprocess.run(['curl','-sS','-o',f'vid/{n}.mp4',url],check=True)
    subprocess.run(['ffmpeg','-nostdin','-y','-loglevel','error','-sseof','-0.15','-i',f'vid/{n}.mp4','-frames:v','1','-q:v','2',f'img/{n}_fim.jpg'],check=True)
    print('ok',n)
