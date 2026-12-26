from pathlib import Path
exec(Path('src/world.py').read_text(encoding='utf-8-sig'))
exec(Path('src/studio.py').read_text(encoding='utf-8-sig'))
exec(Path('src/botany.py').read_text(encoding='utf-8-sig'))
title=['','Lightcycle','MineTrain','Racer','Rapids'][K]
exec(Path('src/'+title.lower()+'.py').read_text(encoding='utf-8-sig'))
vegetation()
flush()
if K==4:
 for obj0 in groups['Water'].objects:
  if obj0.type!='MESH' or 'foam' not in obj0.name:continue
  g0=obj0.data
  data=g0.attributes.new(name='wash',type='FLOAT',domain='POINT')
  w0=np.array([sin(pi*j/14)**.55*fac for fac in (0,1,1,0)for j in range(15)],dtype=np.float32)
  data.data.foreach_set('value',np.resize(w0,len(g0.vertices)))
refine()
if args[1] in ('check','inspect'):exec(Path('src/check.py').read_text())
group('Optics')
cam=S.camera=obj('Director',B.data.cameras.new('Super 35'))
cam.data.clip_end=1550;cam.data.clip_start=.064;cam.data.sensor_width=36
def show(g,mode):
 for ob in groups[g].objects:
  for t,x in [(0,True),(6,False),(18,True)]:
   ob.hide_render=ob.hide_viewport=x if mode else not x
   key(ob,'hide_render',t);key(ob,'hide_viewport',t)
for g in groups:
 if g in ['Landscape','Shell','Decor','Woodland','Tunnel','Canopy']:show(g,False)
 if g=='Highlight':show(g,True)
S.frame_start=1;S.frame_end=fps*total;S.render.fps=fps
for t,n in [(0,'01  Overview'),(6,'02  Structure'),(18,'03  Vehicle'),(23,'04  POV'),(end,'05  Epilogue')]:
 S.timeline_markers.new(n,frame=t*fps+1)
timeline=[]
for i in range(S.frame_end):
 t=i/fps;d=position(t)
 for j,car in enumerate(cars):
  dt=(d-j*(2.72 if K==1 else 3.05))%L
  p,r=cart(dt,j)
  setpose(car,t,p,r)
 pos,target,lens,*up=cine(t,d)
 rot=orient((target-pos).normalized(),up[0] if up else Z)@Q(X,pi/2)
 setpose(cam,t,pos,rot)
 cam.data.lens=lens;key(cam.data,'lens',t)
 def project(p):
  x,y,z=rot.inverted()@(p-pos)
  return [round(.5-x*lens/(z*36),6),round(.5+y*lens/(z*20.25),6)]
 timeline.append([float(d),at(d),list(point(d)),[project(point(j)) for j,n in landmarks]])
out=Path('work')/str(K);out.mkdir(exist_ok=True)
(out/'timeline.json').write_text(json.dumps(dict(fps=fps,pov=start,end=end,duration=total,frames=timeline,marks=landmarks),ensure_ascii=False),encoding='utf8')
S.render.engine='CYCLES';S.cycles.device='GPU';S.cycles.samples=6 if K==3 else 5
pref=B.context.preferences.addons['cycles'].preferences
pref.compute_device_type='OPTIX';pref.get_devices()
for d in pref.devices:d.use=d.type=='OPTIX'
S.cycles.use_denoising=True;S.cycles.denoiser='OPTIX';S.cycles.denoising_use_gpu=True
S.cycles.use_adaptive_sampling=False;S.cycles.use_animated_seed=False;S.cycles.max_bounces=3
S.cycles.diffuse_bounces=2;S.cycles.glossy_bounces=2;S.cycles.sample_clamp_indirect=4
B.context.preferences.filepaths.save_version=0;S.render.use_persistent_data=True;S.render.resolution_x=3840;S.render.resolution_y=2160;S.render.resolution_percentage=100
S.render.image_settings.file_format='JPEG';S.render.image_settings.quality=97
S.view_settings.view_transform='AgX';S.view_settings.look='AgX - Medium High Contrast';S.view_settings.exposure=[0,.09,-.23,-.16,-.22][K]
S.render.filepath='//../work/%d/f'%K
S.frame_set(1)
for area in B.context.screen.areas:
 if area.type=='VIEW_3D':
  area.spaces.active.region_3d.view_perspective='CAMERA';area.spaces.active.overlay.show_overlays=False;area.spaces.active.clip_end=1600
S['Attribution']='© OpenStreetMap contributors, ODbL. Approximate 3D reconstruction, see research notes.'
B.ops.wm.save_as_mainfile(filepath=str(Path('models',title+'.blend').absolute()),compress=True,relative_remap=False)
print('Scene ready',title, 'triangles approx',sum(len(a.polygons)*2 for a in B.data.meshes),flush=True)
if args[1] in ('inspect','preview'):
 S.render.resolution_percentage=63;S.cycles.samples=7
 for t in map(float,args[2:]):
  S.frame_set(round(t*fps)+1);S.render.filepath=str(out.absolute()/('test%05d.jpg'%round(100*t)))
  B.ops.render.render(write_still=True)
elif args[1]=='movie':
 S.render.use_overwrite=False
 if len(args)>2:S.cycles.samples=int(args[2])
 S.render.filepath=str(out.absolute()/'f')
 B.ops.render.render(animation=True)
