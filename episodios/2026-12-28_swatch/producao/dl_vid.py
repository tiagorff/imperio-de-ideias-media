import json,sys,subprocess,os
F=sys.argv[1]
S=dict(zip("cAIlIySSwOZqbpv1xadQ bb1cwI7b3jDMBoJjQQWt pZvawKuA4EJ8r0dgmGzP 9LCkKtmhNmJMs7Kfxj7b UDRtXig1OyIdKUDd2gZy A04IRfAfHrJLzroTJo8S W6zInikHIKtBaazK01R0 tumMPuxl9ln22QseQrud njWcaLYv8NA5rCWnp1Y7 9Y5WIYVRAlQn73oTalcv bBRaTd6ijr6UHKQ72yDi CBxQdfj5j5xZEcd3RM0S WA1Qw0RSAxBuU6doWg44".split(),
 "capa pergunta astron empregos liquidacao eta pecas zurique nome segundo milhoes grupo final".split()))
os.makedirs('done',exist_ok=True)
d=json.load(open(F))
for m in d.get('media',[]):
    url=m['master_url']; sess=[s for s in S if s in url]
    if not sess: continue
    n=S[sess[0]]
    if os.path.exists(f'done/{n}'): continue
    subprocess.run(['curl','-sS','-o',f'vid/{n}.mp4',url],check=True)
    subprocess.run(['ffmpeg','-nostdin','-y','-loglevel','error','-sseof','-0.15','-i',f'vid/{n}.mp4','-frames:v','1','-q:v','2',f'img/{n}_fim.jpg'],check=True)
    open(f'done/{n}','w').close(); print('ok',n)
