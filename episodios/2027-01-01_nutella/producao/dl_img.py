import json,sys,subprocess,os
F=sys.argv[1]
S=dict(zip("Qy5efxOcoNpCTpcZCFu0 IOUxV4aaMiyCi1rO932T aoAgIeczmQTsYk8k4eDO yqATJUEzGo2h7zIXewA9 wMXBAD74bY5IEMnilAMN rvZFdwmdVGq5M26ixOGi 95vcpXWxTrR48l7pmwp5 l2ABriWSJOi3Wz1RkCfa NAsxBqFl2MUG9aMwGBXs zoqpaePOHHDJp3f16qz8 bFWnCyVEiR9MwlmOTQiQ 8gemwJAiuE7lY1Km1Fc2 5In4LjZOzu3A4qOtMD69 oHbVOHFhrEm3hNm0ebwS".split(),
 "capa pacote posguerra confeiteiro avela mistura carnaval faca fatia pote fabrica mundo langhe cafe".split()))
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
