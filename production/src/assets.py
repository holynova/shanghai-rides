import json,subprocess,os,hashlib,concurrent.futures as futures
from pathlib import Path
for folder in ('work','assets'):Path(folder).mkdir(exist_ok=True)
def get(url,dest,md5=None):
 if dest.exists() and (not md5 or hashlib.md5(dest.read_bytes()).hexdigest()==md5):return True
 p=subprocess.run(['curl.exe','-sSfL','-A','SHDR-study-visualization/2.0','--retry','2','--max-time','75',url,'-o',str(dest)])
 if p.returncode:return False
 return (not md5 or hashlib.md5(dest.read_bytes()).hexdigest()==md5)
def download(id):
 dest=Path('work',id+'.json')
 if not get('https://api.polyhaven.com/files/'+id,dest):return
 meta=json.loads(dest.read_text())
 for name,size,fmt in ([('hdri','4k','hdr')] if 'hdri' in meta else [('Diffuse','2k','jpg'),('Displacement','1k','jpg'),('Rough','1k','jpg')]):
  spec=meta.get(name,{}).get(size,{}).get(fmt)
  if spec==None:print(id,name,'missing');continue
  ok=get(spec['url'],Path('assets',id+'_'+name+'.'+fmt),spec['md5'])
  print(id,name,ok,flush=True)
with futures.ThreadPoolExecutor(4) as pool:list(pool.map(download,['rock_face','mossy_rock','rough_wood','coated_pine','forest_floor','kloppenheim_03_puresky','evening_road_01_puresky','autumn_park','bark_brown_01','rock_04','aerial_grass_rock','concrete_wall_007','metal_plate','paving_stones_02']))
