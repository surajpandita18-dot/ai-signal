# Voice v2: splice best re-record takes into voice-edit2.wav, insert story pauses (room tone),
# and write map.json (old timeline -> new timeline) used to warp video, SFX and music.
import json, re, subprocess, numpy as np, soundfile as sf
SR=48000
T=json.load(open('../video/src/timeline.json')); LN={l['id']:l for l in T['lines']}; ORDER=[l['id'] for l in T['lines']]
RW=json.load(open('rerecord-words.json'))
n=lambda x: re.sub(r'[^a-z0-9]','',x.lower())
def load(p):
    raw=subprocess.run(['ffmpeg','-v','error','-i',p,'-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout
    return np.frombuffer(raw,np.float32).copy()
old=load('voice-edit2.wav'); rr=load('rerecord-raw.m4a')
PICK={ # take window in rerecord-raw, first/last target words, old line ids replaced
 1:((217.5,234.0),'in','well',['r01-01','r01-03']), 2:((243.15,250.9),'medical','else',['r01-04','r01-04']),
 3:((20.5,39.6),'it','agree',['r01-06','r01-07']), 4:((272.7,284.8),'so','found',['r01-08','r01-09']),
 5:((72.1,82.9),'nobody','back',['r02-07','r02-08']), 6:((83.8,90.0),'impossible','impossible',['r03-04','r03-04']),
 7:((90.9,102.3),'read','twice',['r04-17','r04-18']), 8:((108.7,120.4),'and','nothing',['r04-21','r04-21']),
 9:((132.0,140.6),'lapines','you',['r05-02','r05-03']), 10:((348.4,355.6),'same','live',['r05-09','r05-09']),
 11:((177.3,186.7),'the','yes',['r06-09','r06-10']), 12:((368.4,382.9),'this','open',['r07-12','r07-14']),
}
def bound_before(lid):
    i=ORDER.index(lid); s=LN[lid]['s']
    if i==0: return 0.0
    pe=LN[ORDER[i-1]]['e']; return max(pe+(s-pe)/2, s-0.25) if s>pe else s
def bound_after(lid):
    i=ORDER.index(lid); e=LN[lid]['e']
    if i==len(ORDER)-1: return e+0.35
    ns=LN[ORDER[i+1]]['s']; return min(e+(ns-e)/2, e+0.25) if ns>e else e
def lufs(x):
    sf.write('/tmp/_l.wav',x,SR); o=subprocess.run(['ffmpeg','-i','/tmp/_l.wav','-af','ebur128','-f','null','-'],capture_output=True,text=True).stderr
    return float(re.findall(r'I:\s+(-?[\d.]+) LUFS',o)[-1])
def eqmatch(x):
    sf.write('/tmp/_e.wav',x,SR)
    subprocess.run(['ffmpeg','-v','error','-y','-i','/tmp/_e.wav','-af','lowshelf=f=200:g=-1.5,equalizer=f=600:t=q:w=0.8:g=2.5','-ac','1','-ar',str(SR),'-c:a','pcm_f32le','/tmp/_e2.wav'],check=True)
    y,_=sf.read('/tmp/_e2.wav',dtype='float32'); return y
TARGET=lufs(old)  # whole-voice speech loudness: every take lands at the same level
print('target LUFS',TARGET)
events=[]
for k,((a,b),fw,lw,(l0,l1)) in PICK.items():
    ws=[w for w in RW if a<=w['s']<b]
    i0=next(i for i,w in enumerate(ws) if n(w['w'])==fw)
    i1=max(i for i,w in enumerate(ws) if n(w['w'])==lw)
    ts=ws[i0]['s']-0.06; te=ws[i1]['e']+0.18
    take=rr[int(ts*SR):int(te*SR)].copy()
    if k==9:  # stray syllable between "on purpose." and "So"
        m0,m1=int((137.75-ts)*SR),int((138.20-ts)*SR); take[m0:m1]*=0.03
    take=eqmatch(take)
    oa=bound_before(l0); ob=bound_after(l1)
    g=TARGET-lufs(take)
    take*=10**(g/20)
    pad_a=min(0.12,max(0.0,LN[l0]['s']-oa)); pad_b=min(0.18,max(0.0,ob-LN[l1]['e']))
    import difflib
    ow=[w for w in T['words'] if LN[l0]['s']-0.05<=w['s']<=LN[l1]['e']]
    nw=[w for w in ws[i0:i1+1]]
    sm=difflib.SequenceMatcher(None,[n(w['w']) for w in ow],[n(w['w']) for w in nw],autojunk=False)
    anc=[(ow[bl.a+j]['s'], pad_a+(nw[bl.b+j]['s']-ts)) for bl in sm.get_matching_blocks() for j in range(bl.size)]
    events.append(dict(kind='replace',oa=round(oa,3),ob=round(ob,3),audio=take,pad_a=pad_a,pad_b=pad_b,anchors=anc,note=f'line {k}: {l0}..{l1}, take {ts:.2f}-{te:.2f}, gain {g:+.1f} dB'))
for t,d,why in [(78.88,0.45,'before "It collected them"'),(207.63,0.55,'before "Pirate libraries"'),(331.77,0.5,'after the callback quote'),
                (344.88,1.0,'after "She got nothing", before Ch3'),(483.02,0.55,'before "For now"'),(509.41,0.5,'before "ANI hadn\'t"')]:
    events.append(dict(kind='hold',oa=t,ob=t,len=d,note=why))
events.append(dict(kind='cut',oa=638.97,ob=640.31,note='repeated "is a sign ANI"'))
events.sort(key=lambda e:e['oa'])
# room tone: quietest 0.6 s of the old voice
w=int(0.6*SR); hop=int(0.05*SR); best=min(range(0,len(old)-w,hop),key=lambda i: float(np.mean(old[i:i+w]**2)))
room=old[best:best+w]
def tone(sec):
    k=int(sec*SR); r=np.tile(room, k//len(room)+1)[:k]; return r
def xfade(a,b,ms=25):
    k=int(ms/1000*SR); k=min(k,len(a),len(b))
    if k<2: return np.concatenate([a,b])
    ra=np.cos(np.linspace(0,np.pi/2,k))**1; rb=np.sin(np.linspace(0,np.pi/2,k))
    return np.concatenate([a[:-k], a[-k:]*ra+b[:k]*rb, b[k:]])
out=np.zeros(0,np.float32); seg=[]; t=0.0
for e in events:
    if e['oa']>t:
        piece=old[int(t*SR):int(e['oa']*SR)]; ns=len(out)/SR
        out=xfade(out,piece) if len(out) else piece; seg.append(dict(kind='copy',oa=t,ob=e['oa'],na=ns,nb=len(out)/SR))
    ns=len(out)/SR
    if e['kind']=='replace':
        piece=np.concatenate([tone(e['pad_a']),e['audio'],tone(e['pad_b'])]).astype(np.float32)
        out=xfade(out,piece); seg.append(dict(kind='stretch',oa=e['oa'],ob=e['ob'],na=ns,nb=len(out)/SR,note=e['note'],anchors=[(round(a_,3),round(ns+b_,3)) for a_,b_ in e['anchors']])); t=e['ob']
    elif e['kind']=='cut':
        seg.append(dict(kind='cut',oa=e['oa'],ob=e['ob'],na=ns,nb=ns,note=e['note'])); t=e['ob']
    else:
        out=xfade(out,tone(e['len']).astype(np.float32),15); seg.append(dict(kind='hold',oa=e['oa'],ob=e['oa'],na=ns,nb=len(out)/SR,note=e['note'])); t=e['oa']
end=len(old)/SR; ns=len(out)/SR; out=xfade(out,old[int(t*SR):]); seg.append(dict(kind='copy',oa=t,ob=end,na=ns,nb=len(out)/SR))
# visual timeline ends 2.3 s after the voice
OLD_DUR=T['duration']; seg[-1]['ob']=OLD_DUR; seg[-1]['nb']=seg[-1]['na']+(OLD_DUR-seg[-1]['oa'])
sf.write('v2/voice-v3-raw.wav',out,SR,subtype='FLOAT')
json.dump({'old_duration':OLD_DUR,'new_duration':round(seg[-1]['nb'],3),'segments':seg},open('v2/map3.json','w'),indent=1)
for s in seg:
    if s['kind']!='copy': print(f"{s['kind']:7s} old {s['oa']:7.2f}-{s['ob']:7.2f} -> new {s['na']:7.2f}-{s['nb']:7.2f}  {s.get('note','')}")
print('new duration', round(seg[-1]['nb'],2), 'old', OLD_DUR)
