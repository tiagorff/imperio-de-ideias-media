import json,sys,subprocess,os
F=sys.argv[1]
S=dict(zip("BR1JvUP51i5ZfywmoBrV m1Hp3n2e2La3fSPGm0bo 8PQQVvUzClzElOc77hdY z8hZeSoZfAm1L9qCUlrT cuP00QoCSQp7Ids6v8fM CssPZIM7z95024maNZWb MpXMNdD2eXyq96RemtVI 3k5jk3vlVnqRKb1r3B71 eRRlsWIdBEWPgUpwL1Nc V8eNdCrGo8s07ci5zECm JpD7B4Y7rvm3plexbpfp 6M6lEebfmjHhKrLYcesn sNVrzI8zjnBfzgnDMG2X J2po88ph8YvVFraBL7eS".split(),
 "capa pacote posguerra confeiteiro avela mistura carnaval faca fatia pote fabrica mundo langhe cafe".split()))
os.makedirs('done',exist_ok=True); os.makedirs('vid_raw',exist_ok=True)
d=json.load(open(F))
for m in d.get('media',[]):
    url=m['master_url']; sess=[s for s in S if s in url]
    if not sess: continue
    n=S[sess[0]]
    if os.path.exists(f'done/{n}'): continue
    subprocess.run(['curl','-sS','-o',f'vid_raw/{n}.mp4',url],check=True)
    subprocess.run(['ffmpeg','-nostdin','-y','-loglevel','error','-i',f'vid_raw/{n}.mp4','-vf','scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,fps=30','-c:v','libx264','-preset','veryfast','-crf','16','-g','15','-pix_fmt','yuv420p','-an',f'vid/{n}.mp4'],check=True)
    subprocess.run(['ffmpeg','-nostdin','-y','-loglevel','error','-sseof','-0.15','-i',f'vid/{n}.mp4','-frames:v','1','-q:v','2',f'img/{n}_fim.jpg'],check=True)
    open(f'done/{n}','w').close(); print('ok',n)
