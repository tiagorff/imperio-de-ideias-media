import json,sys,subprocess,os
F=sys.argv[1]
S=dict(zip("g962LLrxuVWBaSTpnySA mR1LimpKD5jrSf7tKROZ 6VTHtEl4FeOiWKArkPBL gU8U52arz3UewXWZyZap 6ejgik99UVlsq8846KhZ 7yeSK8cCKmjyTnzZZc80 vlZNsV4hFSxPzaHObdnQ PKJKaOoCTUJ8byn7sSf2 n12LIwKB8Kfq5gUmWimm 6ZPNIkxqD6etAbUCj2MI DK4xHnEmnGJyhjLoMRVF SvXbAqqXOcbIqE2WJ66A".split(),
 "capa segredo viuva sogro lei guerra russia turvo mesa garrafas grandedama final".split()))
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
