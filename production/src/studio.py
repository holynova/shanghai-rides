"""V2 · calibrated sky lighting, material response, machined edges, assembly hardware."""
from pathlib import Path
import mathutils
def asset(asset,space='sRGB'):
 im=B.data.images.load(str(Path('assets',asset).resolve()),check_existing=True)
 if im.colorspace_settings.name!=space:im.colorspace_settings.name=space
 if not im.packed_file:im.pack()
 return im
def studio_sky(study=False):
 w=S.world;nt=w.node_tree;n=nt.nodes;f=nt.links.new
 for no in list(n):
  if no.type not in ['OUTPUT_WORLD','BACKGROUND']:n.remove(no)
 bg=n.get('Background')
 night=K==1 and not study
 sky='evening_road_01_puresky' if night else ('kloppenheim_03_puresky' if K in [3,4] else 'autumn_park')
 world=shader(nt,'TexEnvironment');world.image=asset(sky+'_hdri.hdr','Linear Rec.709')
 rot=shader(nt,'VectorRotate');rot.rotation_type='Z_AXIS';rot.inputs['Angle'].default_value=[0,-2.64,1.49,-1.87,.25][K]
 tc=shader(nt,'TexCoord');f(tc.outputs['Generated'],rot.inputs['Vector']);f(rot.outputs[0],world.inputs[0])
 low=shader(nt,'VectorMath');low.operation='MINIMUM';low.inputs[1].default_value=(4,4,4);f(world.outputs[0],low.inputs[0])
 # retain the solar disc for reflective surfaces and split the illumination into a soft sky and a key
 lp=shader(nt,'LightPath')
 sky2=shader(nt,'VectorMath');sky2.operation='MINIMUM';sky2.inputs[1].default_value=(70,70,70);f(world.outputs[0],sky2.inputs[0])
 mix=shader(nt,'MixRGB');f(lp.outputs['Is Glossy Ray'],mix.inputs[0]);f(low.outputs[0],mix.inputs[1]);f(sky2.outputs[0],mix.inputs[2])
 mul=shader(nt,'VectorMath');mul.operation='MULTIPLY'
 mul.inputs[1].default_value=(.36,.53,1.) if night else (.81,.94,1.08)
 f(mix.outputs[0],mul.inputs[0]);f(mul.outputs[0],bg.inputs[0])
 bg.inputs[1].default_value=.26 if night else (1.52 if K==2 else 1.12)
 sun.data.energy=.57 if night else [0,4.8,5.83,5.25,5.72][K]
 sun.data.color=rgb('7999ff' if night else ('ffd196' if K==2 else 'ffe1b6'))
 sun.data.angle=radians(2.4 if K==2 else 1.68)
 sun.rotation_euler=(-V(([0,0,1],[-.65,.55,.58],[-.72,-.48,.56],[-.8,-.48,.66],[.79,-.35,.84])[K])).to_track_quat('-Z','Y').to_euler()
 if study:
  bg.inputs[1].default_value=1;sun.data.color=rgb('ffe9cc');sun.data.energy=3.1
 for i,no in enumerate(n):no.location=((i%4-4)*320,(i//4)*-370)
studio_sky()
def panel(p,target,w,h,watts,c):
 ob=light(p,watts,c,1,'AREA')
 ob.data.shape='RECTANGLE';ob.data.size=w;ob.data.size_y=h
 ob.rotation_euler=(V(target)-V(p)).to_track_quat('-Z','Y').to_euler()
 return ob
def surface(name,tex,tile,tint,amt,height,roughness=.75,rotate=(0,0,0),scalez=1):
 m=mats[name];nt=m.node_tree;f=nt.links.new;n=nt.nodes
 for node in list(n):
  if node.type not in ['OUTPUT_MATERIAL','BSDF_PRINCIPLED']:n.remove(node)
 bs=n['Principled BSDF'].inputs
 tc=shader(nt,'TexCoord');mapping=shader(nt,'Mapping')
 mapping.inputs['Scale'].default_value=(1/tile,1/tile,scalez/tile);mapping.inputs['Rotation'].default_value=rotate
 f(tc.outputs['Object'],mapping.inputs['Vector'])
 def look(kind):
  img=shader(nt,'TexImage');img.image=asset(tex+'_'+kind+'.jpg','sRGB' if kind=='Diffuse' else 'Non-Color')
  img.projection='BOX';img.projection_blend=.265
  f(mapping.outputs[0],img.inputs[0]);return img.outputs[0]
 mix=shader(nt,'MixRGB');mix.blend_type='MULTIPLY';mix.inputs[0].default_value=amt;mix.inputs[2].default_value=(*tint,1)
 f(look('Diffuse'),mix.inputs[1]);f(mix.outputs[0],bs['Base Color'])
 rn=shader(nt,'Math');rn.operation='MULTIPLY_ADD';rn.inputs[1].default_value=.36;rn.inputs[2].default_value=roughness-.235
 f(look('Rough'),rn.inputs[0]);f(rn.outputs[0],bs['Roughness'])
 bn=shader(nt,'Bump');bn.inputs['Strength'].default_value=.63;bn.inputs['Distance'].default_value=height
 f(look('Displacement'),bn.inputs['Height']);f(bn.outputs[0],bs['Normal'])
 n.get('Principled BSDF').location=(100,500);n.get('Material Output').location=(460,500)
 for i,node in enumerate(list(n)[2:]):node.location=(-1320+285*(i%4),500-420*(i//4))
def brushed(name,c,smooth,metal=0,coat=0,micro=.00013,scale=90):
 m=mats[name];nt=m.node_tree;f=nt.links.new;bs=nt.nodes['Principled BSDF'].inputs
 bs['Base Color'].default_value=color(c);m.diffuse_color=color(c);bs['Metallic'].default_value=metal;bs['Coat Weight'].default_value=coat;bs['Coat Roughness'].default_value=.19
 tc=shader(nt,'TexCoord');ns=shader(nt,'TexNoise');ns.inputs['Scale'].default_value=scale;ns.inputs['Detail'].default_value=2
 f(tc.outputs['Object'],ns.inputs[0])
 z=shader(nt,'Math');z.operation='MULTIPLY_ADD';z.inputs[1].default_value=.26;z.inputs[2].default_value=smooth-.13;f(ns.outputs[0],z.inputs[0]);f(z.outputs[0],bs['Roughness'])
 if micro:
  bn=shader(nt,'Bump');bn.inputs['Strength'].default_value=.34;bn.inputs['Distance'].default_value=micro
  f(ns.outputs[0],bn.inputs['Height']);f(bn.outputs[0],bs['Normal'])
 tc.location=(-975,100);ns.location=(-749,100);z.location=(-454,240)
 if micro:bn.location=(-456,-45)
for spec in [('gasket','0c1219',.61),('leather','182431',.52),('trim','dbe0dd',.18,.86),('bolts','929da9',.3,.88),('pads','304450',.51),('enamel','ffcc39',.28,.29),('chrome','e6eeef',.115,.96),('gun','363f48',.295,.78),('brass','d6a052',.28,.82),('bronze','b76f32',.34,.72),('carbon','192331',.29,.46),('groove','242836',.42,.49),('ochreLight','ff9630',.22,.24,3.5),('safety','ffcd21',.32,.12),('bar','ffc22c',.41),('stitch','ba9c66',.59),('tyre','1d2027',.61),('galvanized','9aa5ac',.36,.75),('lens','c8ecf2',.17,.58),('tread','656978',.54,.78),('joint','343934',.89),('ash','d2bf94',.67),('panel','cfdddf',.25,.53)]:mat(*spec)
def finishes(study=False):
 for a in [('steel','acb3b9',.224,.86,.13,.00012,36),('alloy','525f70',.37,.73,.18,.00022,17),('rubber','131b23',.61,.01,.04,.00095,228),('black','17212a',.31,.22,.15,.00038,135),('leather','182636',.55,.0,.09,.00184,265),('tyre','181a21',.63,.02,.02,.00145,152),('bar','fbb32b',.49,.01,.13,.00085,181),('carbon','1a202c',.29,.56,.41,.00033,180),('pads','354451',.56,.05,.12,.0018,157),('green','91bc21',.25,.19,.62),('yellow','ffbd1b',.29,.25,.31),('orange','fb560d',.275,.24,.35),('blue','114793',.31,.22,.28),('pumpkin','f65a12',.33,.14,.35,.00038,54),('indigo','40356e',.27,.37,.32,.00067,24),('ivory','ede8da',.34,.31,.22),('silver','bdd1df',.24,.68,.31),('shell','132144',.22,.66,.27),('teal','087679',.34,.23,.29)]:
  if a[0] in mats:brushed(*a)
 for spec in [
 ('pave','concrete_wall_007',2.7,(1,1.03,1.08),.75,.027,.75),
 ('sand','concrete_wall_007',3.6,(1.6,1.24,.81),1,.026,.78),
 ('tread','metal_plate',.56,(1.86,2.16,3.4),.97,.008,.39),
 ('timber','rough_wood',2.26,(1.41,.77,.41),.95,.012,.56,(0,0,1.57),1.15),
 ('plank','coated_pine',1.38,(2.42,3.9,5.28),1,.008,.47),
 ('ash','rough_wood',1.5,(1.77,1.28,.79),.96,.012,.54),
 ('bark','bark_brown_01',2.04,(.53,.46,.38),.82,.027,.77),
 ('dirt','forest_floor',3.9,(.43,.56,.66),.86,.052,.78),
 ('grass','aerial_grass_rock',17.52,(.39,.91,.83),.93,.21,.79),
 ('stone','rock_04',2.74,(.86,.91,.96),.94,.13,.71),
 ('feldspar','rock_04',3.89,(1.38,1.18,.91),.94,.141,.72),
 ('ochre','rock_face',3.14,(1.55,1.61,1.28),.94,.126,.69),
 ('limestone','mossy_rock',3.83,(1.44,1.32,1.11),.94,.12,.65),
 ('moss','mossy_rock',2.38,(.47,.83,.37),.91,.094,.68),
 ('mud','rock_face',2.31,(1.12,1.12,.94),.84,.071,.63),
 ('basalt','mossy_rock',3.29,(.53,.56,.6),.94,.145,.53),
 ('shale','rock_face',3.61,(.68,.84,.94),.89,.126,.56)]:
  if spec[0] in mats and mats[spec[0]].users>0:surface(*spec)
def soften():
 for g,coll in groups.items():
  for ob in coll.objects:
   if ob.type!='MESH' or not ob.data.polygons:continue
   name=ob.data.materials[0].name.split('.')[0]
   if name not in ['pumpkin','timber','plank','brass','tread','pads','indigo','yellow','orange','green','blue','black','red','groove','bar','rubber','leather','ivory','panel','teal','alloy','gold','ash','chrome','navy','brick','silver','galvanized','steel','enamel','gasket','carbon','gun','tyre','bolts','safety','trim']:continue
   if ob.data.polygons[0].use_smooth:continue
   if len(ob.modifiers):continue
   m=ob.modifiers.new('Edge radii','BEVEL');m.segments=3 if g in pivots else 2;m.width=.017 if g in pivots else .008
   if name in ('blue','green','red','orange','teal','yellow') and g=='Landscape':m.width=.048
   if name in ('leather','pads','bar','tyre'):m.width=.035
   if name in ('tread','brass','trim','bolts','chrome'):m.width=.004
   m.angle_limit=radians(37);m.harden_normals=True;m.use_clamp_overlap=True
   m=ob.modifiers.new('Weighted highlights','WEIGHTED_NORMAL');m.keep_sharp=True
def bolt(p,n=Z,r=.036,metal='bolts',washer=True):
 n=V(n).normalized();p=V(p)
 if washer:pipe(p,p+n*r*.25,r*1.43,'gun',10)
 pipe(p+n*r*.23,p+n*r*.89,r,metal,6)
 pipe(p+n*r*.87,p+n*.96*r,r*.57,'groove',6)
def flange(p,n,r,m='galvanized',count=8):
 p=V(p);n=V(n).normalized()
 pipe(p-n*r*.15,p+n*r*.15,r*1.41,m,24)
 pipe(p-n*r*.048,p+n*r*.048,r*1.425,'groove',24)
 a,b=basis(n)
 for c,s in circle(count):bolt(p+(a*c+b*s)*1.18*r+n*r*.143,n,r*.087,'trim',False)
def grip(a,b,r,m='rubber',steps=10):
 a=V(a);b=V(b);d=(b-a).normalized()
 pipe(a,b,r,m,24)
 for h in range(steps+1):
  p=a.lerp(b,h/steps)
  pipe(p-d*.003,p+d*.003,r*1.055,'gasket',20)
 for p in [a,b]:pipe(p-d*.006,p+d*.006,r*1.12,'trim',20)
def rounded(p,size,m,rad=.09,axes=(X,Y,Z),sub=4):
 # profile with chamfered upper and lower shoulders
 p=V(p);w,l,h=[x*.5 for x in size];u,j,k=axes
 ra=min(w*.91,l*.91,rad);lip=min(ra*.48,h*.67)
 verts=[];polys=[]
 for layer,(height,shr) in enumerate([(-h,lip),(-h+lip*.29,lip*.293),(-h+lip,0),(h-lip,0),(h-lip*.29,lip*.293),(h,lip)]):
  count=4*(sub+1)
  for si,(sx,sy) in enumerate([(1,1),(-1,1),(-1,-1),(1,-1)]):
   for a in range(sub+1):
    ang=(a/sub+si)*pi/2
    verts.append(p+k*height+u*(sx*(w-ra)+cos(ang)*(ra-shr))+j*(sy*(l-ra)+sin(ang)*(ra-shr)))
    if layer:
     idx=si*(sub+1)+a;v1=idx+(layer-1)*count;v2=(idx+1)%count+(layer-1)*count
     polys.append((v1,v2,v2+count,v1+count))
 polys.extend((tuple(reversed(range(count))),tuple(range(count*5,count*6))))
 mesh(verts,polys,m,True)
def refine():
 finishes();soften()
 for key0,m in mats.items():
  if key0.startswith('Foliage') or key0 in ('grass','bark','dirt','moss','mud','basalt','shale','feldspar','limestone','stone','ochre'):
   nt=m.node_tree;f=nt.links.new;op=nt.nodes.get('Material Output').inputs[0]
   ray=shader(nt,'LightPath');mr=shader(nt,'MapRange');mr.inputs[1].default_value=17;mr.inputs[2].default_value=195;mr.inputs[4].default_value=.142 if K in (2,4) else .215
   f(ray.outputs['Ray Length'],mr.inputs[0]);fac=shader(nt,'Math');fac.operation='MULTIPLY';f(mr.outputs[0],fac.inputs[0]);f(ray.outputs[0],fac.inputs[1])
   air=shader(nt,'Emission');air.inputs[0].default_value=(.027,.06,.14,1) if K==1 else (.35,.423,.52,1)
   blend=shader(nt,'MixShader');f(fac.outputs[0],blend.inputs[0]);f(op.links[0].from_socket,blend.inputs[1]);f(air.outputs[0],blend.inputs[2]);f(blend.outputs[0],op)
   for l,no in enumerate([ray,mr,fac,air,blend]):no.location=(l*249-650,-1160)
 for x in B.data.images:
  if x.source=='FILE' and not x.packed_file:x.pack()
