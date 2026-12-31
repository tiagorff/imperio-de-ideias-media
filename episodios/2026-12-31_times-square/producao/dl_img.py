import json,sys,subprocess,os
F=sys.argv[1]
S=dict(zip("eSyBQ7tfoOgS904eaVLZ qj32Aj6vVNqeMG8aWnDW km6xZrG1J5UWqK9wZpOh R6Gm5JbYGimRoXTEXVI8 XilooCaToAK28NOIPHRu Hm6jdDtaGad4NwxryUFy UKaXpDAiwfO5NfCXCzRw O80tHIyQ6Y0UJxZVkuLB 08pknofIgKaYHpu7az2T Mb41Os3flZ8XzBjCnPfC uXIZ1snVN7nx9KEVItxY REJ4tB0raMXmvbNYfLlM".split(),
 "capa proibicao ochs torre fogos proibe navios bola ritual mudanca hoje final".split()))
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
