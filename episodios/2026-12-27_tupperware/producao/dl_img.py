import json,sys,subprocess,os
F=sys.argv[1]
S=dict(zip("TCQhOoQKrRUcBF7d6ueP GAm4KL4CL4fIpSg1eBfg o71fExRgebWHL6O8IY5e 8DmtJkqk7tVQNuy5bq6T jtyeDzAfi60Hw3yLaYLA JJctzzYkPC4TL7CKm24v gdmoVmvE3gp7khVd44AR gEHvfSks9d9ZoA2CHoWg EZbrWQgAUAnrTjWQh6mA zqRzqu7TwRL0pjLDYGlp ImjxikriOYN9O5UlBYE4 iHxZtzaU99QwOue93rVy aWa92wqfrMsl3EdHYICi".split(),
 "capa pergunta tupper tampa detroit truque equipe lojas revista demite resposta venda final".split()))
d=json.load(open(F))
for m in d.get('media',[]):
    url=m['master_url']; sess=[s for s in S if s in url]
    if not sess: continue
    name=S[sess[0]]
    if os.path.exists(f'img/{name}.png'): continue
    subprocess.run(['curl','-sS','-o',f'img/{name}.png',url],check=True)
    subprocess.run(['ffmpeg','-nostdin','-y','-loglevel','error','-i',f'img/{name}.png','-vf','scale=-1:2112:flags=lanczos,unsharp=5:5:0.4','-q:v','2',f'img/{name}.jpg'],check=True)
    print('ok',name,m.get('generation_id'))
