import json,sys,subprocess,os
F=sys.argv[1]
S=dict(zip("5eEbpj9eyX5Jnwbpz3xH 5SmcfeOA5tLljZxrkkNk PHkIoP6mOJHStotv4yHm tUWu9fVjKbygGUZDVnzW SohVnvv7vbOnEdR3EcNg FaP6GAIpvk8MluM66nWP GyMdBiEdzalE7tM3pxW3 lhQofOcx48gz1uIRYNVQ 4DG6nkPZBNOBVcL2Jdtx ubuVZBizeZDbipWOnQbt WJkNNrbfcOqLVQiQ6G52 FSbAtdl73PhsHfdeItig qP5jvujaH3xuPUS9rbZB O3Mwv7IpfiQw9oyU7Xn5".split(),
 "capa devedores florenca papa filiais arte lourenco vira londres bruges batalha prejuizo expulsos final".split()))
d=json.load(open(F))
for m in d.get('media',[]):
    url=m['master_url']; sess=[s for s in S if s in url]
    if not sess: continue
    name=S[sess[0]]
    if os.path.exists(f'img/{name}.png'): continue
    subprocess.run(['curl','-sS','-o',f'img/{name}.png',url],check=True)
    subprocess.run(['ffmpeg','-nostdin','-y','-loglevel','error','-i',f'img/{name}.png','-vf','scale=-1:2112:flags=lanczos,unsharp=5:5:0.4','-q:v','2',f'img/{name}.jpg'],check=True)
    print('ok',name,m.get('generation_id'))
