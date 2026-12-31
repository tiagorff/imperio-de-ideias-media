import json,sys,subprocess,os
F=sys.argv[1]
S=dict(zip("fGxBjgB4Ty8CMOnmMxDW 2p5aGdED33d6Aix6aii1 HopbGyO1cnfVIA2ThQaR K5Dcyuu5KuKkku34XT5V nMH7bBHhVKEz7nn6MUSM PR4bwPTneblljLfz5IkI pvaMLbQIBucC1d5goMsD U8mtXf0GqXZKih6l1XTM D7kFNL1dKp52wyyg7RlT 6NvD4iGif6l5Q1oDQBpv nvOxmOGa3gINEW0TvCDD 0yaeQ0JSS9FmvIQkv3SJ".split(),
 "capa proibicao ochs torre fogos proibe navios bola ritual mudanca hoje final".split()))
os.makedirs('done',exist_ok=True); os.makedirs('vid_raw',exist_ok=True)
d=json.load(open(F))
for m in d.get('media',[]):
    url=m['master_url']; sess=[s for s in S if s in url]
    if not sess: continue
    n=S[sess[0]]
    if os.path.exists(f'done/{n}'): continue
    subprocess.run(['curl','-sS','-o',f'vid_raw/{n}.mp4',url],check=True)
    # recodifica (30 fps, GOP 15) para decodificar rápido no render
    subprocess.run(['ffmpeg','-nostdin','-y','-loglevel','error','-i',f'vid_raw/{n}.mp4','-vf','scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,fps=30','-c:v','libx264','-preset','veryfast','-crf','16','-g','15','-pix_fmt','yuv420p','-an',f'vid/{n}.mp4'],check=True)
    subprocess.run(['ffmpeg','-nostdin','-y','-loglevel','error','-sseof','-0.15','-i',f'vid/{n}.mp4','-frames:v','1','-q:v','2',f'img/{n}_fim.jpg'],check=True)
    open(f'done/{n}','w').close(); print('ok',n)
