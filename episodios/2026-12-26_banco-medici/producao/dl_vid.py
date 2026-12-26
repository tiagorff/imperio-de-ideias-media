import json,sys,subprocess,os
F=sys.argv[1]
S=dict(zip("VN1Lq14SgiEqBLDdRy7t h01WxhL28q2hWuVqA5Wt 1cLytWnuC26XgBH9uwO8 wXdnAoYrh9Dr0uUt71X3 veMtakdHKdGYZbIlMDkU 6jlUVTE9YIHKTjzLX6t7 6FHnnpC5pE0J3P3EizHS bJNxYejdufXugiswSsJ9 4AXbxN0FENJHX4z8kZ5W KPR31gj2nWaZdcXMMaSV ONM3ugk7THZKZ3VjeKVE 4Xjc6njc0f94sgdG76I9 XkD3CfGqxEMM0kRPyYwr MmzfuOlvvJTqc8J79kyX".split(),
 "capa devedores florenca papa filiais arte lourenco vira londres bruges batalha prejuizo expulsos final".split()))
d=json.load(open(F))
for m in d.get('media',[]):
    url=m['master_url']; sess=[s for s in S if s in url]
    if not sess: continue
    n=S[sess[0]]
    if os.path.exists(f'vid/{n}.mp4'): continue
    subprocess.run(['curl','-sS','-o',f'vid/{n}.mp4',url],check=True)
    subprocess.run(['ffmpeg','-nostdin','-y','-loglevel','error','-sseof','-0.15','-i',f'vid/{n}.mp4','-frames:v','1','-q:v','2',f'img/{n}_fim.jpg'],check=True)
    print('ok',n)
