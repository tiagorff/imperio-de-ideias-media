import json,re,subprocess
# Pausas inseridas: 0,45 s antes do re-gancho e 0,35 s antes do clímax (como no EP11)
INS=[(31.64,0.45),(36.12,0.35)]
def f(t):
    return t+sum(d for p,d in INS if t>=p)
pts=[0]+[p for p,_ in INS]+[None]
fc='';parts=[]
for i,(p,d) in enumerate(INS):
    a=pts[i]
    fc+=f'[0:a]atrim={a}:{p},asetpts=PTS-STARTPTS[s{i}];aevalsrc=0:d={d}:s=44100:c=mono[z{i}];'
    parts+=[f'[s{i}]',f'[z{i}]']
fc+=f'[0:a]atrim=start={INS[-1][0]},asetpts=PTS-STARTPTS[last];'
parts.append('[last]')
fc+=''.join(parts)+f'concat=n={len(parts)}:v=0:a=1[o]'
subprocess.run(['ffmpeg','-y','-loglevel','error','-i','narracao_raw.mp3','-filter_complex',fc,'-map','[o]','-ac','1','-c:a','libmp3lame','-b:a','192k','narracao.mp3'],check=True)
raw=json.load(open('scribe_words.json'))
ws=raw['words'] if isinstance(raw,dict) else raw
out_ws=[]
for w in ws:
    if w.get('type','word')!='word': continue
    t=w['text']
    if t.startswith('[') or t.endswith(']'): continue
    if t=='mais' and 13.95<w['start']<14.01: continue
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
