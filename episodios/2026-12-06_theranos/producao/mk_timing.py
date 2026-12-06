import json,re,subprocess
SP=1.05; KEEP=0.15
toks=open('sil.txt').read().split('\n')
sil=[];s=None
for t in toks:
    if t.startswith('S'): s=float(t[2:])
    elif t.startswith('E'): sil.append((s,float(t[2:])))
cuts=[]  # (a,b) removed
for a,b in sil:
    keep=0.30 if abs(b-57.51)<0.05 else KEEP
    if b-a>keep: m=(a+b)/2; cuts.append((m-(b-a-keep)/2, m+(b-a-keep)/2))
def f(t):
    r=0
    for a,b in cuts:
        if t>=b: r+=b-a
        elif t>a: r+=t-a
    return (t-r)/SP
# audio
keeps=[];p=0
for a,b in cuts: keeps.append((p,a)); p=b
keeps.append((p,63.72))
fc=''.join(f'[0:a]atrim={a:.3f}:{b:.3f},asetpts=PTS-STARTPTS[s{i}];' for i,(a,b) in enumerate(keeps))
fc+=''.join(f'[s{i}]' for i in range(len(keeps)))+f'concat=n={len(keeps)}:v=0:a=1,atempo={SP}[o]'
subprocess.run(['ffmpeg','-y','-loglevel','error','-i','narracao_raw.mp3','-filter_complex',fc,'-map','[o]','-c:a','libmp3lame','-b:a','192k','narracao.mp3'],check=True)
raw=json.load(open('scribe_words.json'))
ws=raw['words'] if isinstance(raw,dict) else raw
tags={'[animado,','contando','um','segredo]','[intrigado]','[tenso,','rápido]','[suspense,','devagar]','[revelando]','[reflexivo]'}
out_ws=[]
for w in ws:
    if w.get('type','word')!='word': continue
    t=w['text']
    if t.startswith('[') or t.endswith(']'): continue
    if w['start']<0.15: continue
    if t=='mais' and (30.9<w['start']<30.95 or 36.59<w['start']<36.62): continue
    out_ws.append(w)
lines=[re.sub(r'\[.*?\]','',l).strip() for l in open('roteiro.txt').read().strip().split('\n')]
words=[[round(f(w['start']),3),round(f(w['end']),3),w['text']] for w in out_ws]
out=[];k=0
for i,l in enumerate(lines,1):
    n=len(l.split()); seg=words[k:k+n]; k+=n
    assert [s[2] for s in seg]==l.split(),(i,[s[2] for s in seg],l)
    out.append({"i":i,"start":seg[0][0],"end":seg[-1][1],"text":l})
assert k==len(words),(k,len(words))
total=round(out[-1]['end']+1.8,2)
json.dump({"lines":out,"total":total},open('timing.json','w'),ensure_ascii=False)
json.dump(words,open('words.json','w'),ensure_ascii=False)
for o in out: print(o['i'],o['start'],o['end'],o['text'][:50])
print('total',total,'palavras',len(words))
