from pathlib import Path
exec(Path('src/world.py').read_text(encoding='utf8'))
exec(Path('src/studio.py').read_text(encoding='utf-8-sig'))
studio_sky(True)
title=['','Lightcycle','MineTrain','Racer','Rapids'][K];tag=['','Lightcycle 01','Ore wagon 01','Racer','Expedition raft'][K]
S.name='02 • Assembly'
file=str(Path('models',title+'.blend').absolute())
up=pivot('01 • Cabin');middle=pivot('02 • Guidance');lower=pivot('03 • Base')
mat('silver','abcdf9',.28,.5,.15)
with B.data.libraries.load(file,link=False) as (a,b):
 b.objects=[x for x in a.objects if x.startswith(tag+' ') and '|' in x]
for item in b.objects:
 if item==None:continue
 old=item.name.split('| ')[-1].split('.')[0]
 if K==4 and old=='foam':continue
 parent=middle if (K==4 and old in ['rubber','timber']) else up
 item.parent=parent
 groups[parent.name].objects.link(item)
group(middle.name)
if K in (1,2,3):
 r=[0,.67,.57,.98][K]
 length=[0,4,4.2,8.9][K]
 for j in [-1,1]:
  pipe((j*r,-length/2,0),(j*r,length/2,0),.096,'steel',24)
  if K==3:
   cube((j*2.03,0,.043),(.2,length,.87),'orange')
   cube((j*2.03,0,.43),(.23,length,.12),'yellow')
   cube((j*.41,0,.04),(.38,length*.93,.19),'alloy')
  elif K==1:
   pipe((j*.73,-length/2,-.132),(j*.73,length/2,-.132),.035,'ice')
  else:
   cube((.47*j,0,-.42),(.19,length,.23),'bark')
 for tt in np.arange(-length/2+.21,length/2,.59):
  y=float(tt)
  cube((0,y,-.177),(2*r+.41,.211,.16),'timber' if K==2 else 'alloy')
  for j in [-1,1]:
   cube((j*r,y,-.104),(.291,.21,.078),'alloy')
   pipe((j*(r+.146),y,-.141),(j*(r+.146),y,-.044),.044,'gold',6)
  if K==1:
   for j in [-1,1]:beam((0,y,-.53),(j*.68,y,-.124),.11,'silver')
  if K==3:
   cube((0,y,-.281),(4,length*.064,.114),'pumpkin' if 'pumpkin' in mats else 'orange')
   for j in [-1,1]:
    cube((j*.41,y,.141),(.225,.541,.034),'steel')
 if K==1:pipe((0,-length/2,-.5),(0,length/2,-.5),.24,'alloy',24)
 group(lower.name)
 for y in [-length*.353,length*.353]:
  z=[0,-.74,-.54,-.39][K]
  cube((0,y,z),(r*2+.65,.27,.23),'bark' if K==2 else ('blue' if K==3 else 'alloy'))
  for j in [-1,1]:
   bot=V((j*(r+.15),y,z-1.21));top1=V((j*r,y,z))
   if K==2:
    beam(bot,top1,.18,'bark')
    beam(bot,(-j*r,y,z),.101,'timber')
   else:
    pipe(bot,top1,.143,'blue' if K==3 else 'steel',16)
    pipe(bot,bot+Z*.2,.22,'alloy',16)
   cube(bot-Z*.11,(.56,.58,.28),'pave')
else:
 group(lower.name)
 cube((0,0,-.79),(5.37,4.75,.35),'stone')
 for j in [-1,1]:
  cube((j*2.53,0,-.066),(.34,4.75,1.45),'stone')
  pipe((j*2.316,-2.37,.21),(j*2.316,2.37,.21),.13,'bark',18)
 cube((0,0,-.32),(4.68,4.73,.48),'teal')
 for j in range(30):
  x=rnd(-2.08,2.08);y=rnd(-2.26,1.41)
  tube([(x,y,-.071),(x+.116,y+.42,-.05),(x+.153,y+.81,-.073)],.018,'ice')
if K<4:
 group(middle.name)
 for j in [-1,1]:
  for tt in np.arange(-length/2+.21,length/2,.59):
   y=float(tt)
   cube((j*r,y,-.102),(.42,.189,.067),'gun')
   for x in (-.15,.15):bolt((j*r+x,y,-.067),Z,.031,'chrome')
   if K==3:
    for x in [-.15,.15]:cube((j*.41+x,y,.16),(.039,.55,.044),'bronze')
  group(lower.name)
  for y in [-length*.353,length*.353]:
   bot=V((j*(r+.15),y,z-1.21))
   if K!=2:flange(bot+Z*.225,Z,.161,'galvanized',6)
   for a,c in itertools.product([-1,1],repeat=2):bolt(bot+V((a*.202,c*.206,.026)),Z,.033,'bolts')
   bolt((j*r,y-.132,z),-Y,.054)
  group(middle.name)
else:
 for j in [-1,1]:
  for y in [-1.85,-.61,.61,1.85]:
   cube((j*2.448,y,.146),(.33,.166,.596),'gun')
   for z in [-.02,.315]:bolt((j*2.268,y,z),-j*X,.047,'brass')
flush()
refine()
group('Studio')
sun.data.energy=3.35;sun.data.color=rgb('ffe2b8')
bg=S.world.node_tree.nodes['Background'];bg.inputs[1].default_value=.83
for l,c,e in [((3,4,3),'7fcaff',540),((-4,-2,4),'ffcd94',470),((0,-1,5),'ecf9ff',345)]:
 light(l,e,c,2)
cam=S.camera=obj('Exploded axonometric',B.data.cameras.new('Telecentric lens'))
cam.data.type='ORTHO';cam.data.ortho_scale=[0,16.1,16.5,24.7,18.8][K];cam.data.shift_x=-.154
S.frame_end=6*fps;S.render.fps=fps
marks=[]
for i in range(6*fps):
 t=i/fps
 travel=ease((t-.23)/1.61)*(1-ease((t-4.28)/1.52))
 a=math.radians(34-22*t/6)
 look=Z*[0,-.23,-.18,.08,.23][K]
 d=V((cos(a),-sin(a),.413+.058*sin(t*.71))).normalized()
 cam.location=d*31+look;cam.rotation_euler=(-d).to_track_quat('-Z','Y').to_euler()
 key(cam,'location',t);key(cam,'rotation_euler',t)
 for ob,sign in [(up,1),(lower,-1)]:
  ob.location=Z*travel*sign*[0,1.86,1.85,2.79,2.13][K]
  key(ob,'location',t)
 def proj(p):
  x,y,z=cam.rotation_euler.to_quaternion().inverted()@(p-look)
  return [.5-cam.data.shift_x+x/cam.data.ortho_scale,.5-y*16/9/cam.data.ortho_scale]
 marks.append([proj(ob.location+V((0,-half,h))) for ob,half,h in [(up,[0,1,1.31,3,1.21][K],.83),(middle,[0,1.71,1.96,3.76,1.71][K],.01),(lower,[0,1.4,1.48,3.11,2.3][K],-.93 if K<4 else -.39)]])
S.render.engine='CYCLES';S.cycles.device='GPU';S.cycles.samples=8
pref=B.context.preferences.addons['cycles'].preferences
pref.compute_device_type='OPTIX';pref.get_devices()
for dev in pref.devices:dev.use=dev.type=='OPTIX'
S.cycles.use_denoising=True;S.cycles.denoiser='OPTIX';S.cycles.denoising_use_gpu=True;S.cycles.max_bounces=2
S.render.use_persistent_data=True;S.render.resolution_x=3840;S.render.resolution_y=2160;S.render.resolution_percentage=100
S.render.film_transparent=True;S.render.image_settings.file_format='PNG';S.render.image_settings.color_mode='RGBA';S.render.image_settings.compression=38
S.view_settings.look='AgX - Medium High Contrast';S.view_settings.exposure=.33
S.render.filepath='//parts'
out=Path('work')/str(K)
(out/'parts.json').write_text(json.dumps(marks))
S.frame_set(163);B.context.preferences.filepaths.save_version=0
for ar in B.context.screen.areas:
 if ar.type=='VIEW_3D':
  ar.spaces.active.region_3d.view_perspective='CAMERA';ar.spaces.active.overlay.show_overlays=False
B.ops.wm.save_as_mainfile(filepath=str((out/'parts.blend').absolute()),compress=True,relative_remap=False)
if args[1]=='make':pass
elif args[1]=='test':
 S.render.filepath=str((out/'study.png').absolute());B.ops.render.render(write_still=True)
else:
 S.render.filepath=str((out/'parts').absolute());B.ops.render.render(animation=True)
