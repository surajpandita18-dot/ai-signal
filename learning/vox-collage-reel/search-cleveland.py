import json,sys,urllib.request,urllib.parse
def get(u):
    r=urllib.request.Request(u,headers={'User-Agent':'reel-builder/1.0'});return json.load(urllib.request.urlopen(r,timeout=40))
for q in sys.argv[1:]:
    d=get('https://openaccess-api.clevelandart.org/api/artworks/?'+urllib.parse.urlencode({'q':q,'cc0':'','has_image':1,'limit':8,'fields':'id,title,type,creation_date,images'}))
    print('==',q,d['info']['total'])
    for o in d['data']:
        im=(o.get('images') or {}).get('web',{}).get('url','')
        print(' ',o['id'],'|',(o.get('type') or '')[:12],'|',(o.get('creation_date') or '')[:12],'|',o['title'][:60],'|',im)
