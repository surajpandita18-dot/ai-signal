for q in "$@"; do echo "## $q"; curl -s -G "https://commons.wikimedia.org/w/api.php" -A "reel-research/1.0" -d action=query -d format=json -d generator=search --data-urlencode "gsrsearch=$q filetype:bitmap" -d gsrnamespace=6 -d gsrlimit=10 -d prop=imageinfo -d iiprop=url\|size\|extmetadata -d iiurlwidth=1600 | python3 -c "
import json,sys
d=json.load(sys.stdin)
for p in (d.get('query',{}).get('pages',{}) or {}).values():
  ii=p['imageinfo'][0];m=ii.get('extmetadata',{})
  lic=m.get('LicenseShortName',{}).get('value','?');art=m.get('Artist',{}).get('value','')
  import re;art=re.sub('<[^>]+>','',art)[:30]
  print(' ',ii['width'],ii['height'],lic,'|',p['title'][5:60],'|',ii.get('thumburl'),'|',art)"; done
