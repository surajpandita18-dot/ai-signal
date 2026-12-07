# Captions: spoken timing from the final voice, spelling and punctuation from SCRIPT.md.
import json, re, difflib
S=open('SCRIPT.md').read().split('## SHORTS')[0]
lines=[]
for raw in S.splitlines():
    if raw.startswith('> ') and not raw.startswith('> **[YOUR TEST') and not raw.startswith('> (b)'):
        lines.append(raw[2:].replace('(a) ','').replace('//',' '))
    q=re.match(r'\*\*\[QUOTE CARD, you read it\]\*\* (.*)',raw)
    if q: lines.append(q.group(1))
toks=' '.join(lines).replace('…','… ').split()
n=lambda x: re.sub(r'[^a-z0-9]','',x.lower().replace('’',"'"))
W=json.load(open('audio/v2/final4-words.json'))
sm=difflib.SequenceMatcher(None,[n(t) for t in toks],[n(w['w']) for w in W],autojunk=False)
ts=[None]*len(toks); te=[None]*len(toks)
for b in sm.get_matching_blocks():
    for k in range(b.size): ts[b.a+k]=W[b.b+k]['s']; te[b.a+k]=W[b.b+k]['e']
# fill unmatched tokens by interpolation
i=0
while i<len(toks):
    if ts[i] is None:
        j=i
        while j<len(toks) and ts[j] is None: j+=1
        a=te[i-1] if i>0 else 0.0; b=ts[j] if j<len(toks) else a+0.4*(j-i)
        step=(b-a)/(j-i+1)
        for k in range(i,j): ts[k]=a+step*(k-i+0.5); te[k]=ts[k]+step*0.9
        i=j
    else: i+=1
matched=sum(1 for b in sm.get_matching_blocks() for _ in range(b.size))
for i_ in range(len(toks)-1):
    if toks[i_]=='a' and toks[i_+1]=='website.' and i_<20: toks[i_]='her'
    if toks[i_]=='her' and toks[i_+1]=='doctor' and 'condition' in ' '.join(toks[max(0,i_-4):i_]): toks[i_]='a'
    if toks[i_]=='her' and toks[i_+1]=='treatment.': toks[i_]='a'
caps=[]; cur=[]
def flush():
    if cur: caps.append((ts[cur[0]],te[cur[-1]],' '.join(toks[k] for k in cur)))
for k,t in enumerate(toks):
    L_=len(' '.join(toks[x] for x in cur+[k])) if cur else 0
    if cur and (L_>84 or te[k]-ts[cur[0]]>6.0 or ts[k]-te[cur[-1]]>0.9):
        # avoid orphaning the last 1-3 words of a sentence in the next cue
        end=next((j for j in range(k,min(k+3,len(toks))) if re.search(r'[.?!”"]$',toks[j])),None)
        if end is not None and ts[k]-te[cur[-1]]<=0.9:
            brk=[i_ for i_,x in enumerate(cur[:-1]) if re.search(r'[,…;:—.?!]$',toks[x]) and len(' '.join(toks[y] for y in cur[:i_+1]))>=14]
            if brk:
                h=cur[:brk[-1]+1]; t_=cur[brk[-1]+1:]
                cur=h; flush(); cur=t_
            elif len(' '.join(toks[x] for x in cur+list(range(k,end+1))))<=96: pass
            else: flush(); cur=[]
        else:
            flush(); cur=[]
    cur.append(k)
    if re.search(r'[.?!”"]$',t) and len(' '.join(toks[x] for x in cur))>28: flush(); cur=[]
flush()
def wrap(s):
    if len(s)<=42: return s
    w=s.split(); best=None
    for i in range(1,len(w)):
        a,b=' '.join(w[:i]),' '.join(w[i:]); sc=max(len(a),len(b))
        if best is None or sc<best[0]: best=(sc,a+'\n'+b)
    return best[1]
fmt=lambda t: f"{int(t//3600):02d}:{int(t%3600//60):02d}:{int(t%60):02d},{int(round((t%1)*1000)) if round((t%1)*1000)<1000 else 999:03d}"
NUM=[('five point eight five billion','5.85 billion'),('five point eight five','5.85'),('one point five billion dollars','$1.5 billion'),('a billion and a half','$1.5 billion'),
 ('three thousand dollars','$3,000'),('three hundred billion','300 billion'),('twenty million','20 million'),('sixty million dollars','$60 million'),
 ('twelve thousand','12,000'),('seven million','7 million')]
def numfix(x):
    for a,b in NUM: x=re.sub(a,b,x,flags=re.I)
    return x
caps=[(a,b,numfix(s_)) for a,b,s_ in caps]
caps=[(max(a,ts[0]-0.1) if i==0 else a,b,s_) for i,(a,b,s_) in enumerate(caps)]
out=[]
for i,(a,b,s) in enumerate(caps,1):
    nb=caps[i][0]-0.02 if i<len(caps) else b+0.6
    b=min(max(b+0.25,a+1.0),nb)
    out.append(f"{i}\n{fmt(a)} --> {fmt(b)}\n{wrap(s)}\n")
open('the-ai-data-heist.en.srt','w').write('\n'.join(out))
