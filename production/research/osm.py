import xml.etree.ElementTree as ET
import math
osm=ET.parse("research/map.osm").getroot()
ns={p.attrib['id']:((float(p.attrib['lon'])-121.66)*95350,(float(p.attrib['lat'])-31.145)*110900) for p in osm.findall('node')}
ws={int(w.attrib['id']):([ns[t.attrib['ref']] for t in w.findall('nd')],{u.attrib['k']:u.attrib['v'] for u in w.findall('tag')})for w in osm.findall("way")}
if __name__=='__main__':
 for i,(p,t) in ws.items():
  if 'attraction' in t or any(k in str(t) for k in ('漂流','矿山','极速','冲天','雷鸣','coaster')):print(i,len(p),[round(x)for x in p[0]],round(sum(math.dist(a,b)for a,b in zip(p,p[1:]))),t.get('name'),t.get('attraction'))
