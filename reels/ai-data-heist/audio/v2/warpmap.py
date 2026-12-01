import json
M=json.load(open('audio/v2/map3.json')); S=M['segments']
import re
TL=json.load(open('video/src/timeline.json'))['words']
nn=lambda x: re.sub(r'[^a-z0-9]','',x.lower())
KEY={'open','sign','yes','legal','wasnt','nothing','impossible','hard','expensive','again','agree','else','heist','different','public','model','safe','window','just','twice','settlement','accident','purpose','you','rights','live','well','face','india','found','law','back','whom','taken','nobody'}
keyold={round(w['s'],3) for w in TL if nn(w['w']) in KEY}
pts=[]
KEYNEW=set()
for s in S:
    k=s['kind']
    if k=='copy': pts += [(s['na'],s['oa']),(s['nb'],s['ob'])]
    elif k=='stretch':
        pts.append((s['na'],s['oa']))
        for ol,nw in s['anchors']:
            if s['na']+0.05<nw<s['nb']-0.05 and s['oa']<ol<s['ob']:
                pts.append((nw,ol))
                if round(ol,3) in keyold: KEYNEW.add(round(nw,3))
        pts.append((s['nb'],s['ob']))
    elif k=='hold':
        pts=[p for p in pts if not (s['na']-0.4<p[0]<=s['na'])]
        pts += [(s['na']-0.4,s['oa']-0.4),(s['nb'],s['oa'])]
    elif k=='cut':
        pts=[p for p in pts if not (s['na']-0.3<p[0]<=s['na'])]
        pts += [(s['na']-0.3,s['oa']-0.3),(s['na']+0.2,s['ob'])]
pts.sort()
# keep segment boundaries always; thin anchors to >=1.0 s apart, then drop any point that makes speed leave [0.55, 1.8]
fixed=set(KEYNEW)
for s_ in S:
    fixed.add(round(s_['na'],3)); fixed.add(round(s_['nb'],3))
    if s_['kind']=='hold': fixed.add(round(s_['na']-0.4,3))
    if s_['kind']=='cut': fixed.add(round(s_['na']-0.3,3)); fixed.add(round(s_['na']+0.2,3))
clean=[]
for n,o in pts:
    n,o=round(n,3),round(o,3)
    keep = n in fixed or not clean or (n-clean[-1][0]>=0.6)
    if clean and (n<=clean[-1][0]+0.05 or o<=clean[-1][1]+0.01): continue
    if keep: clean.append((n,o))
def speeds(c): return [(c[i+1][1]-c[i][1])/(c[i+1][0]-c[i][0]) for i in range(len(c)-1)]
changed=True
while changed:
    changed=False; sl=speeds(clean)
    for i,x in enumerate(sl):
        if (x<0.4 or x>2.5):
            # drop the interior endpoint that is not fixed (prefer the right one)
            for j in (i+1,i):
                if 0<j<len(clean)-1 and clean[j][0] not in fixed:
                    clean.pop(j); changed=True; break
            if changed: break
clean[-1]=(round(M['new_duration'],3),round(M['old_duration'],3))
json.dump({'duration':M['new_duration'],'points':clean},open('video/src/warp.json','w'))
sl=[(clean[i+1][1]-clean[i][1])/(clean[i+1][0]-clean[i][0]) for i in range(len(clean)-1)]
print(len(clean),'points; old/new speed min %.2f max %.2f'%(min(sl),max(sl)))
print('extreme:',[(clean[i],round(x,2)) for i,x in enumerate(sl) if x<0.45 or x>3.5][:12])
