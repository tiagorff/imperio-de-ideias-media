import json,sys,subprocess,os
F=sys.argv[1]
S=dict(zip("SP7nnwlTvSpZ12koKMQ6 E70uibT6DLl2GM62pwZX EDGPYXqnmnBek9IYOPYh pfvR94iN73CkD5pQnuaI yurPbfw4QCm4WyLw3WR1 IW2za9TNkY34VUByLfMs KGTrDrPuIqKZzx3BQ4Ww w55o5xBuZ5xRg6X2n3XE twVOZKOedF1quA0V7bPt SMwoylHS11T4SPjJdlAx qSgPPplCqesVvhPY0APQ 0wcdlmLSMBxQbCU7oXUm Cf6FdVmflCLcLwwW82su 9ciZJQqKjFt7rCLmBKLv".split(),
 "capa pilha farmacia capital caixa batedeira faltava vira silvio compra acqua aeroporto hoje final".split()))
d=json.load(open(F))
for m in d.get('media',[]):
    url=m['master_url']; sess=[s for s in S if s in url]
    if not sess: continue
    n=S[sess[0]]
    if os.path.exists(f'vid/{n}.mp4'): continue
    subprocess.run(['curl','-sS','-o',f'vid/{n}.mp4',url],check=True)
    subprocess.run(['ffmpeg','-nostdin','-y','-loglevel','error','-sseof','-0.15','-i',f'vid/{n}.mp4','-frames:v','1','-q:v','2',f'img/{n}_fim.jpg'],check=True)
    print('ok',n)
