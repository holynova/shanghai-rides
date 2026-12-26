import bpy as B,sys,os,math,random,json,itertools
import numpy as np
from mathutils import Vector as V,Matrix,Quaternion as Q
from math import pi,sin,cos,radians,sqrt,exp,atan2,tau
from random import uniform as rnd,choice
from functools import lru_cache
args=sys.argv[sys.argv.index('--')+1:]
K=int(args[0]);random.seed(3100+K);np.random.seed(80+K)
B.ops.wm.read_factory_settings(use_empty=True)
S=B.context.scene
fps=60;duration=[0,52,64,27,65][K];start=23;end=start+duration;total=end+5
base=os.path.abspath('.')
Z=V((0,0,1));X=V((1,0,0));Y=V((0,1,0));O=V()
def v(p):return V(p)
def lerp(a,b,t):return a+(b-a)*t
def sat(t):return max(0,min(1,t))
def ease(t):t=sat(t);return t*t*(3-2*t)
def rgb(c):return tuple((int(c[i:i+2],16)/255)**2.2 for i in (0,2,4))
def color(c):return (*rgb(c),1.)
def shader(tree,kind):return tree.nodes.new('ShaderNode'+kind)
mats={}
def mat(name,c,rough=.52,metal=0,light=0,noise=0,dep=.4,bump=0):
 m=B.data.materials.new(name);m.use_nodes=True;m.diffuse_color=color(c)
 tree=m.node_tree;f=tree.links.new;bs=tree.nodes.get('Principled BSDF').inputs
 bs['Base Color'].default_value=color(c);bs['Roughness'].default_value=rough;bs['Metallic'].default_value=metal
 if light:
  bs['Emission Color'].default_value=color(c);bs['Emission Strength'].default_value=light
  m.cycles.emission_sampling='NONE'
 if noise:
  cc=shader(tree,'TexCoord');no=shader(tree,'TexNoise');f(cc.outputs['Object'],no.inputs['Vector'])
  no.inputs['Scale'].default_value=noise;no.inputs['Detail'].default_value=4;no.inputs['Roughness'].default_value=.68
  ramp=shader(tree,'ValToRGB');f(no.outputs[0],ramp.inputs[0])
  for e,mul,pos in zip(ramp.color_ramp.elements,[1-dep,1+dep],[.28,.72]):
   e.position=pos;e.color=(*[j*mul for j in rgb(c)],1)
  f(ramp.outputs[0],bs['Base Color'])
  if bump:
   bn=shader(tree,'Bump');bn.inputs['Strength'].default_value=.47;bn.inputs['Distance'].default_value=bump;f(no.outputs[0],bn.inputs['Height']);f(bn.outputs[0],bs['Normal'])
 mats[name]=m
 return name
for a in [('steel','a4b2be',.25,.77),('alloy','526277',.36,.63),('black','172333',.42,.34),('rubber','151926',.61),('ivory','edece1',.34,.15),('gold','ecac49',.29,.61),('pine','20432e'),('leaf','5d8230'),('jade','33704a'),('lime','95ae45'),('shade','174632'),('brick','c65933'),('navy','143350'),('red','d83323'),('yellow','ffb515',.29,.12),('teal','008999'),('blue','1761bb'),('orange','fe6018',.31,.18),('green','8bbf20',.29,.16),('dirt','897151',.98,0,0,.4,.54,.13),('stone','948273',.91,0,0,1.5,.5,.18),('bark','60422b',.87,0,0,3,.5,.09),('timber','a66435',.65,0,0,2,.51,.045),('plank','d2914e',.58,0,0,3,.47,.025),('grass','62823d',.88,0,0,.35,.48,.12),('sand','d8be8b',.77,0,0,.8,.38,.06),('pave','adb4b4',.82,0,0,1,.39,.037),('warm','ffb249',.3,0,4),('ice','32d3ff',.27,0,4.5),('lit','fff0c9',.25,0,5),('coral','ff5016',.3,0,4),('deck','13273e',.67,.24),('grid','335067',.4,.13,.46),('chalk','b4cbdc',.36,.34,.23)]:mat(*a)
def world():
 w=S.world=B.data.worlds.new('Sky');w.use_nodes=True;nt=w.node_tree;connect=nt.links.new
 bg=nt.nodes['Background'];night=K==1
 tc=shader(nt,'TexCoord');sp=shader(nt,'SeparateXYZ');connect(tc.outputs[0],sp.inputs[0])
 ramp=shader(nt,'ValToRGB');r=ramp.color_ramp;r.elements.remove(r.elements[1])
 for i,(k,c) in enumerate([(0,'58617e'),(.13,'203269'),(.54,'0b1443'),(1,'07102e')] if night else [(0,'ffe3bd'),(.085,'d9e4e5'),(.3,'87c9f6'),(.85,'3078c6')]):
  e=r.elements.new(k) if i else r.elements[0];e.position=k;e.color=color(c)
 connect(sp.outputs['Z'],ramp.inputs[0])
 mix=shader(nt,'MixRGB');connect(ramp.outputs[0],mix.inputs[1]);mix.inputs[2].default_value=color('65789c' if night else 'fffcf5')
 no=shader(nt,'TexNoise');no.inputs['Scale'].default_value=3.3;no.inputs['Detail'].default_value=6
 mp=shader(nt,'VectorMath');mp.operation='MULTIPLY';mp.inputs[1].default_value=(1.3,1.3,3.2);connect(tc.outputs[0],mp.inputs[0]);connect(mp.outputs[0],no.inputs[0])
 ran=shader(nt,'ValToRGB');ran.color_ramp.elements[0].position=.5;ran.color_ramp.elements[1].position=.69
 ran.color_ramp.elements[1].color=(.2,.2,.2,1) if night else (.95,.95,.95,1)
 connect(no.outputs[0],ran.inputs[0]);connect(ran.outputs[0],mix.inputs[0]);connect(mix.outputs[0],bg.inputs[0])
 bg.inputs[1].default_value=.67 if night else .93
world()
G='Site';groups={};batches={};pivots={}
def group(g):
 global G
 G=g
 if g not in groups:
  c=B.data.collections.new(g);S.collection.children.link(c);groups[g]=c
group(G)
def obj(n,data):
 ob=B.data.objects.new(n,data);groups[G].objects.link(ob);return ob
def light(p,energy,col='ffd99d',radius=1,typ='POINT'):
 d=B.data.lights.new(typ,typ);d.energy=energy;d.color=rgb(col)
 if typ!='SUN':d.shadow_soft_size=radius
 ob=obj('Luminaire',d);ob.location=p;return ob
sun=light((0,0,200),1.05 if K==1 else 4.25,'91bcff' if K==1 else 'ffe4b9',typ='SUN')
sun.rotation_euler=(radians(33),radians(-39),radians(-19));sun.data.angle=.115
def pivot(g):
 group(g)
 pivots[g]=obj(g,None);return pivots[g]
def batch(m,s=False):
 key=(G,m,s)
 if key not in batches:batches[key]=([],[])
 return batches[key]
def mesh(pts,polys,m,s=False):
 a,b=batch(m,s);n=len(a);a.extend(map(tuple,pts));b.extend(tuple(n+j for j in f)for f in polys)
def flush():
 for (g,m,s),(verts,polys) in batches.items():
  group(g);data=B.data.meshes.new(g+' | '+m)
  data.from_pydata(verts,[],polys);data.materials.append(mats[m]);data.update()
  if s:data.polygons.foreach_set('use_smooth',np.ones(len(data.polygons),dtype=bool))
  ob=obj(data.name,data)
  if g in pivots:ob.parent=pivots[g]
 batches.clear()
def cube(p,size,m,axes=(X,Y,Z)):
 p=V(p);a,b,c=[x*(k*.5)for x,k in zip(axes,size)]
 mesh((p-a-b-c,p+a-b-c,p+a+b-c,p-a+b-c,p-a-b+c,p+a-b+c,p+a+b+c,p-a+b+c),((0,3,2,1),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)),m)
def basis(d):
 x=(Z if abs(d.z)<.95 else Y).cross(d).normalized();return x,d.cross(x)
def beam(a,b,w,m,h=None):
 a=V(a);b=V(b);d=b-a;u=d.normalized();x,y=basis(u);cube((a+b)*.5,(w,h or w,d.length),m,(x,y,u))
@lru_cache(None)
def circle(n):return [(cos(i*tau/n),sin(i*tau/n)) for i in range(n)]
@lru_cache(None)
def sides(n,lid):
 return [(j,(j+1)%n,(j+1)%n+n,n+j)for j in range(n)]+([tuple(reversed(range(n))),tuple(range(n,2*n))] if lid else [])
def pipe(a,b,r,m,n=10,r2=None):
 a=V(a);b=V(b);d=(b-a).normalized();x,y=basis(d)
 if r>.055 and n>=8:n=max(n,16)
 ring=[x*ca+y*sa for ca,sa in circle(n)]
 aa=[a+t*r for t in ring];bb=[b+t*(r if r2==None else r2)for t in ring]
 mesh(aa+bb,sides(n,False),m,True)
 mesh(aa+bb,[tuple(reversed(range(n))),tuple(range(n,2*n))],m,True)
def tube(pts,r,m,n=8,close=False):
 pts=list(map(V,pts))
 if len(pts)<2:return
 verts,faces=batch(m,True);st=len(verts);x=None
 for i,p in enumerate(pts):
  d=(pts[(i+1)%len(pts) if close else min(len(pts)-1,i+1)]-pts[i-1 if close else max(0,i-1)]).normalized()
  if x==None:x=basis(d)[0]
  y=d.cross(x).normalized();x=y.cross(d)
  b=len(verts);verts.extend(tuple(p+r*(x*c+y*s))for c,s in circle(n))
  if i or close:
   t=b-n if i else st+(len(pts)-1)*n
   faces.extend((t+j,t+(j+1)%n,b+(j+1)%n,b+j)for j in range(n))
def ring(p,norm,r,w,m,n=30):
 a,b=basis(V(norm).normalized());tube([V(p)+r*(a*c+b*s) for c,s in circle(n)],w,m,8,True)
def strip(a,b,m,s=False):
 a=list(a);b=list(b);mesh(a+b,[(i,i+1,len(a)+i+1,len(a)+i)for i in range(len(a)-1)],m,s)
def ball(p,sz,m,n=10,jit=0,smooth=True):
 p=V(p);sx,sy,sz=(sz,)*3 if isinstance(sz,(float,int)) else sz
 pts=[];f=[];k=n//2
 for i in range(k+1):
  a=(i/k-.5)*3.139
  for j,(c,s) in enumerate(circle(n)):
   h=1+rnd(-jit,jit) if jit else 1
   pts.append(p+V((sx*c*cos(a),sy*s*cos(a),sz*sin(a)))*h)
   l=i*n+j;t=i*n+(j+1)%n
   if i:f.append((l-n,t-n,t,l))
 mesh(pts,f,m,smooth)
def forest(p,h,pine=False):
 p=V(p);pipe(p,p+Z*h*.81,h*.026,'bark',7,h*.009)
 if pine:
  for i in range(4):pipe(p+Z*h*(.22+i*.15),p+Z*h*(.59+i*.145),h*(.195-i*.028),choice(['pine','jade','shade','leaf']),9,.012*h)
 else:
  cm=choice([['leaf','jade','lime'],['pine','jade','leaf'],['jade','shade','pine']])
  for i in range(7):
   x=p+h*V((rnd(-.18,.18),rnd(-.18,.18),rnd(.57,.93)))
   pipe(p+Z*h*.27,x,h*.014,'bark',5,.02)
   ball(x,(.184*h,.17*h,.21*h),choice(cm),8,.18)
   if i<4:
    for c,s in circle(6):
     ball(x+h*V((c*.16,s*.15,rnd(-.1,.16))),(.09*h,.112*h,.1*h),choice(cm),6,.28)
def top(p,z):return V((p[0],p[1],z))
def plinth(w,d):
 group('Highlight')
 cube((0,0,-2.4),(4000,4000,.1),'deck')
 group('Site')
 cube((0,0,-.64),(w,d,1.24),'deck')
 for i in range(-int(w/2),int(w/2)+1,5):cube((i,0,0),(.026,d,.02),'grid')
 for i in range(-int(d/2),int(d/2)+1,5):cube((0,i,0),(w,.026,.02),'grid')
 for sign in [-1,1]:
  cube((0,sign*(d/2-.5),.02),(w-1,.067,.035),'chalk')
  cube((sign*(w/2-.5),0,.02),(.067,d-1,.035),'chalk')
 group('Landscape')
 cube((0,0,-1.75),(1800,1800,3.57),'grass')
def initroute():
 global coords,q,ds,banks,L,qmax
 src=np.load('research/route%d.npz'%K);coords=src['p'];q=src['q'];ds=src['dist'];banks=src['bank'];L=ds[-1];qmax=q[-1]
initroute()
def D(qi):return float(np.interp(qi,q,ds))
def at(t):return float(np.interp(t,ds,q))
def point(t):
 t=t%L if K!=3 else min(max(t,0),L)
 return V(tuple(np.interp(t,ds,c)for c in coords.T))
def pose(t,bnk=True):
 t=t%L if K!=3 else min(max(t,0),L)
 p=point(t);f=(point(t+.22)-point(t-.22)).normalized()
 side=f.cross(Z).normalized() if K!=3 else -Y
 u=side.cross(f)
 if bnk:
  a=float(np.interp(t,ds,banks));side,u=side*cos(a)+u*sin(a),u*cos(a)-side*sin(a)
 return p,f,side,u
def offset(t,x=0,z=0,bank=True):
 p,f,s,u=pose(t,bank);return p+s*x+u*z
def road(t1,t2,step=.4):return np.linspace(t1,t2,math.ceil((t2-t1)/step)+1)
def rail(t1,t2,x,z,r,m,n=8,step=.38):
 tube([offset(t,x,z)for t in road(t1,t2,step)],r,m,n)
def profile(t1,t2,xz,m,step=.45):
 rows=[pose(t)for t in road(t1,t2,step)]
 lines=[[p+x*s+z*u for p,f,s,u in rows]for x,z in xz]
 for a,b in zip(lines,lines[1:]):strip(a,b,m,True)
def safe(p,r,h=999,low=-1):
 hit=coords[::6];hit=hit[(hit[:,2]<h)&(hit[:,2]>low)]
 return not np.any((hit[:,0]-p[0])**2+(hit[:,1]-p[1])**2<r*r)
def key(ob,name,t):
 ob.keyframe_insert(data_path=name,frame=round(t*fps)+1)
def setpose(ob,t,p,rot):
 ob.location=p;ob.rotation_mode='QUATERNION'
 if ob.rotation_quaternion.dot(rot)<0:rot=-rot
 ob.rotation_quaternion=rot
 key(ob,'location',t);key(ob,'rotation_quaternion',t)
def orient(f,u):
 s=f.cross(u).normalized()
 return Matrix([s,f.normalized(),s.cross(f).normalized()]).transposed().to_quaternion()
def cart(t,i=0):
 p,f,s,u=pose(t)
 return p,orient(f,u)
cars=[]
