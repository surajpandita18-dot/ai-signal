import json,re,sys,shutil
T=json.load(open('tok.json'));R=float(sys.argv[1]) if len(sys.argv)>1 else 1.0
M=[("ten kilometres","10 km"),("seventy seven percent.","77%."),("seven deadlines.","7 deadlines."),("two thousand six,","2006,"),("nineteen fifty.","1950."),("ten kilometres","10 km"),("thirty six minutes.","36 minutes."),("two hundred lakes.","200 lakes."),("nineteen seventy six,","1976,"),("one lakh","1 lakh"),("eight percent","8%"),("seventy seven percent.","77%."),("two thousand six.","2006."),("two thousand seven.","2007."),("seven deadlines.","7 deadlines."),("Fourteen years","14 years"),("three acres","3 acres"),("one point two crore","1.2 crore"),("thirty six","36")]
out=[];i=0
while i<len(T):
  hit=None
  for a,b in M:
    w=a.split()
    if [t['w'] for t in T[i:i+len(w)]]==w: hit=(len(w),b);break
  if hit:
    n,b=hit;out.append({'w':b,'s':T[i]['s'],'e':T[i+n-1]['e'],'l':T[i]['l']});i+=n
  else: out.append(T[i]);i+=1
for t in out: t['s']=round(t['s']/R,3);t['e']=round(t['e']/R,3)
json.dump(out,open('tok2.json','w'));print(len(T),len(out),out[-1]['e'])
