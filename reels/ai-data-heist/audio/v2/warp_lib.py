import json
P=json.load(open('/Users/surajpandita/Projects/ai-signal/scripts/ai-data-heist/video/src/warp.json'))['points']
def to_old(t):
    if t<=P[0][0]: return P[0][1]
    for i in range(len(P)-1):
        n0,o0=P[i]; n1,o1=P[i+1]
        if t<=n1:
            u=(t-n0)/(n1-n0); return o0+(o1-o0)*u
    return P[-1][1]
def to_new(o):
    lo,hi=0.0,P[-1][0]
    for _ in range(60):
        m=(lo+hi)/2
        if to_old(m)<o: lo=m
        else: hi=m
    return (lo+hi)/2
