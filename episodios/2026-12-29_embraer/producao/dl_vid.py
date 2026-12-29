import json,sys,subprocess,os
F=sys.argv[1]
S=dict(zip("rHP1vxEVy6SqUwtjul7j R40a4oIXPSkVQ4EHm1aL myc3AcMVlvL5z25EVqgS 7LWLYuGXqDkPDz6p5QRx ZNUNUhJT4mJ9ZsOc5jwE jP6huffvBk5IZcn2DVvG N556uoQCZTZkdpXr9Mza WlfutgpMluiEYkIG41Ed HLeutjaxRByFx1EkXReR xVVBU3dJy1KmuEWskuC4 1j2Gb7s5A9zoEAK7XeB4 Hq1O8cTc27AdSjmiEMWC Qvxrcj50rmvUE72UEMq3".split(),
 "capa pergunta estatal bandeirante falencia jato sucesso oferta pandemia arbitragem pagamento decolagem final".split()))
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
