"""Instanced groves. Branches are real tapered sweeps; each leaf is folded geometry."""
from random import Random
leafnames=[]
for i,c in enumerate(('25431d','446520','657f27','2b562a','7c962d','507335','2d542e','819d3c','a9ab42','56723d','86a045','b2b74a','2a4635','3d592c','536d34','647538')):
 name=mat('Foliage %02d'%i,c,.64)
 tree=mats[name].node_tree;f=tree.links.new
 trans=shader(tree,'BsdfTranslucent');trans.inputs[0].default_value=color(c)
 m=shader(tree,'MixShader');m.inputs[0].default_value=.255;f(trans.outputs[0],m.inputs[2]);f(tree.nodes['Principled BSDF'].outputs[0],m.inputs[1]);f(m.outputs[0],tree.nodes['Material Output'].inputs[0])
 leafnames.append(name)
plants={};planted=[]
def forest(p,h,pine=False):
 x,y,z=p
 if h<.7:return
 if K in (2,4) and (abs(x)<75 and abs(y)<80) and not safe(p,2.3+.135*h,z+h+1,z-1):h*=.72
 planted.append((V((x,y,z-.035)),h,pine))
def canopy(style):
 global G
 # Prototype meshes share one BVH across all placements of that species.
 key='Botanical source %02d'%style
 plant=B.data.collections.new(key)
 state=G;groups[key]=plant;G=key
 rr=Random(2817+style);un=rr.uniform
 def foliage(p,dir,r,leaves,clr,spread):
  for _ in range(leaves):
   t=un(0,tau)
   a=dir.lerp(V((cos(t),sin(t),un(-.85,.47))),.81).normalized()
   stem=p+V((un(-1,1),un(-1,1),un(-.75,.75)))*spread
   w=a.cross(Z).normalized()*r*un(.27,.46);a*=un(.73,1.36)*r
   mid=stem+.47*a+Z*r*.17
   tip=stem+a
   mesh([stem,mid-w,tip,mid+w,mid+Z*r*.106],[(0,1,4),(1,2,4),(2,3,4),(3,0,4)],leafnames[clr+rr.randrange(4)])
 if style in (3,4):
  pipe(O,Z*9.6,.187,'bark',12,.026)
  for a in range(85):
   z=1.24+a*.095;th=a*2.399+un(-.2,.2);axis=V((cos(th),sin(th),0))
   r=(1-z/10)**.72*un(1.42,2.8)
   orig=Z*z;end=orig+axis*r+Z*un(-.48,.17)
   pipe(orig,end,.048,'bark',6,.008)
   for j in range(17):
    s=choice([-1,1]);lean=axis.cross(Z)*s
    d=axis*.62+lean*un(.4,.85)+Z*un(-.42,.68)
    q=orig.lerp(end,(j+.47)/17);u=q+d*(.76-.026*j)
    for i in range(4):
     c=q.lerp(u,i*.25)
     normal=d.cross(Z).normalized()
     x=c+d*.39+V((un(-.11,.11),un(-.11,.11),un(-.16,.15)))
     mesh([c-normal*.132,c+normal*.132,x,c+Z*.17],[(0,1,2),(0,2,3),(1,3,2)],leafnames[12+rr.randrange(4)])
 elif style==5:
  for i in range(70):
   ang=un(0,tau);ax=V((cos(ang),sin(ang),un(.16,1.6))).normalized()
   c=ax*un(.28,.63)
   pipe(O,c,.013,'bark',5,.002)
   foliage(c,ax,.11,11,4,.085)
 elif style==6:
  for i in range(200):
   a=un(0,tau);ax=V((cos(a),sin(a),0));n=ax.cross(Z)
   c=ax*un(.02,.34);h=un(.18,.61)
   v=c+ax*h*.17+Z*h*.62;w=n*un(.007,.024)
   mesh((c-w,c+w,v+w*.56,v-w*.56,v+Z*h*.41+ax*h*.51),((0,1,2,3),(3,2,4)),leafnames[rr.randrange(12)])
 else:
  # uneven primary limbs subdivide into fans of articulated twigs
  stem=O.copy()
  for i in range(8):
   p=stem+V((un(-.157,.157),un(-.157,.157),1.12));pipe(stem,p,.241-.024*i,'bark',10,.22-.024*i);stem=p
  for i in range(29):
   a=i*2.4+un(-.45,.45)
   axis=V((cos(a),sin(a),0));lat=axis.cross(Z)
   z=2.19+.186*i
   orig=stem*z/8.96
   rad=un(1.08,2.53)*(.98 if style!=2 else .71)*(1-.025*i) **.29
   tip=orig+axis*rad+Z*un(.61,1.87)
   elbow=orig.lerp(tip,.5)+lat*un(-.26,.26)+Z*.24
   pipe(orig,elbow,.09,'bark',7,.049);pipe(elbow,tip,.052,'bark',6,.018)
   for j in range(8):
    t=un(.18,.97);p=elbow.lerp(tip,t)
    d=(axis+lat*un(-1.21,1.21)+Z*un(-.37,1.2)).normalized()
    b=p+d*un(.35,1.12)
    pipe(p,b,.023,'bark',5,.007)
    for ii in range(4):
     dd=(d+V((un(-.68,.68),un(-.68,.68),un(-.6,.6)))).normalized()
     pos=b+dd*un(.13,.59)
     pipe(b,pos,.011,'bark',4,.002)
     foliage(pos,dd,un(.147,.226),12,4*(style if style<2 else 1),.196)
 G=state;plants[style]=plant
 return plant
def vegetation():
 global G
 st=random.getstate();state=G;random.seed(4841+K)
 # create templates before populating a single master collection
 for style in range(7):canopy(style)
 group('Woodland')
 master=B.data.collections.new('Nursery · planted landscape')
 def insert(style,p,s):
  ob=B.data.objects.new('Pine' if style in (3,4) else ('Reeds' if style==6 else ('Understory' if style==5 else 'Tree')),None)
  master.objects.link(ob);ob.instance_type='COLLECTION';ob.instance_collection=plants[style];ob.location=p
  ob.rotation_euler=(rnd(-.075,.075),rnd(-.075,.075),rnd(0,tau));ob.scale=(s*rnd(.85,1.18),s*rnd(.85,1.18),s)
  ob.empty_display_size=.07
 if K in (2,4):
  for p,h in fernsp:
   insert(5,p,h*.95)
   for k in range(2):
    insert(6,p+V((rnd(-.28,.29),rnd(-.23,.36),0)),h*rnd(.43,.93))
 for i,(p,h,pine) in enumerate(planted):
  if p.length>(173 if K in (2,4) else 132) and i%2:continue
  insert(choice((3,4)) if pine else choice((0,0,1,2)),p,h*.104)
  if i%3==0 or p.length<65:
   for j in range(2):insert(5,p+V((rnd(-1.4,1.4),rnd(-1.4,1.4),0)),rnd(.82,2.31))
 if K==3:
  for j in [-1,1]:
   for i in range(184):
    p=V((rnd(-33,33),j*rnd(13.68,16.32),.08));insert(5,p,rnd(.68,1.99));insert(6,p,rnd(.42,1.29))
 for i in range(230 if K==3 else 704):
  if K==3:
   x,y=rnd(-37,37),rnd(10.7,28)*choice([-1,1]);p=V((x,y,.093))
   if 16<abs(y)<21.4 or (abs(y)<14 and abs(x)<29):continue
  else:
   t=rnd(0,L)
   p=top(offset(t,choice([1,-1])*rnd(3.3 if K==2 else 5.1,11.74),0,False),.081)
   if K==1:
    if p.x<7 or (p.x+p.y<43 and p.length<92):continue
   if not safe(p,2.4,3):continue
  insert(5,p,rnd(.58,2.43))
  for j in range(2):insert(6,p+V((rnd(-.94,.94),rnd(-.89,.89),0)),rnd(.59,1.65))
 ob=obj('Ecology • linked groves',None);ob.instance_type='COLLECTION';ob.instance_collection=master
 random.setstate(st);G=state
