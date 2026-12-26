"""Fractured bedding, rills, root mats and cave lining in local metre units."""
from mathutils.noise import noise as perlin
from random import Random
stone_palette=('feldspar','ochre','stone','ochre','mud') if K==2 else ('limestone','stone','basalt','shale','limestone')
def rock(p,w,d,h,m='stone',n=11):
 # Preserve a weathered vertical fracture plane while perturbing the sedimentary layers.
 p=V(p);size=max(w,d,h*.55)
 n=12 if size<.52 else (19 if size<1.75 else (25 if size<3.6 else 34))
 a=rnd(0,tau);rot=rnd(-.53,.53);ex=rnd(.59,.96)
 ang=np.arange(n)*(tau/n)+a
 def pw(c):return math.copysign(abs(c)**ex,c)
 dirs=[V((pw(cos(aa))*w,pw(sin(aa))*d,0))for aa in ang]
 lean=V((w*rnd(-.23,.18),d*rnd(-.17,.153),0));base0=rnd(0,3)
 verts=[];faces=[];last=0
 layers=[(-.051,.61),(.032,.93),(.19,1),(.45,.969),(.74,.905),(.91,.797),(.97,.59),(1,.18)]
 if size>1.65:layers=[(-.04,.56),(.025,.89),(.11,.974),(.22,1),(.29,.96),(.32,.942),(.359,.959),(.49,.956),(.61,.918),(.69,.885),(.732,.856),(.768,.858),(.89,.808),(.949,.732),(.993,.538),(1,.245)]
 for i,(z0,radius) in enumerate(layers):
  for j,dr in enumerate(dirs):
   height=.49*dr.x/w+.31*dr.y/d
   nu=V((cos(ang[j])*1.4,sin(ang[j])*1.4,z0*1.21+base0))
   wr=perlin(nu,noise_basis='PERLIN_ORIGINAL')
   detail=perlin(nu*3.31,noise_basis='PERLIN_ORIGINAL')
   r=radius*(1+.274*wr+.112*detail)
   px=p+dr*r+lean*z0
   px.z+=h*(z0+height*.17+.076*wr+.039*detail)
   verts.append(px)
   if i:
    a1=(i-1)*n+j;a2=(i-1)*n+(j+1)%n
    faces.append((a1,a2,a2+n,a1+n))
 last=(len(layers)-1)*n
 faces.extend([tuple(reversed(range(n))),tuple(range(last,last+n))])
 mesh(verts,faces,m,True)
def drape(p,h,r):
 for idx in range(max(3,int(r*4))):
  a=rnd(0,tau);side=V((cos(a),sin(a),0));length=rnd(.59,.99)*h
  start=V(p)+side*r*rnd(.081,.68)
  pts=[start+side*r*.26*sin(l*.28)+X*r*.11*sin(l*.68+idx)-Z*length*l/11 for l in range(12)]
  tube(pts,.011,'vine',5)
  for l,org in enumerate(pts[:-1]):
   for k in (-1,1):
    ax=side*k+V((0,rnd(-.45,.33),-.64));ax.normalize()
    across=ax.cross(Y).normalized();size=rnd(.093,.25)*(1-.036*l)
    a=org+ax*size*.55;t=across*size*.36
    mesh([org,a+t,a-Y*size*.25,a-t,org+ax*size],[(0,1,2),(0,2,3),(2,1,4),(3,2,4)],choice(leafnames[3:9]),True)
fernsp=[]
def fern(p,h):
 if h>.26:fernsp.append((V(p),h))
def cliff(x,y,rx,ry,h,foot=0,green=True):
 p=V((x,y,foot));turn=rnd(0,tau)
 for l in range(5):
  z=l*.18
  a=p+Z*h*z+V((sin(z*2.75+turn)*rx*.119,sin(z*3.42-turn)*ry*.11,0))
  r=rx*(1-.122*l);t=ry*(1-.105*l)
  rock(a,r,t,h*(.381 if l<4 else .311),choice(stone_palette))
  for k in range(9 if rx>6 else 5):
   theta=k*2.3935+turn+l
   loc=V((cos(theta)*r,sin(theta)*t,0))
   b=a+loc*rnd(.663,.799)
   h2=h*rnd(.142,.324)
   rock(b,r*rnd(.183,.383),t*rnd(.219,.36),h2,choice(stone_palette))
   if green and k%3==1:
    c=b+Z*h2*.9
    rock(c,r*.161,t*.16,h*.042,'moss')
    fern(c+Z*.15,rnd(.79,2.33))
    if l<4 and k<5:drape(c+loc*.131,min(3.15,h2),rnd(.44,1.03))
 if green:
  for k in range(6):
   a=p+V((rnd(-.22,.22)*rx,rnd(-.25,.25)*ry,h*rnd(.92,.967)))
   rock(a,rx*.213,ry*.195,.84,'moss')
   fern(a+Z*.47,rnd(1.1,1.87))
  forest(p+Z*h*.949,min(7.62,h*.48),K==2)
def tunnel(a,b,r,h,material):
 ts=road(D(a),D(b),.48);rows=[]
 for i,t in enumerate(ts):
  p,f,s,u=pose(t,False);row=[]
  for j in range(39):
   theta=-.35+(pi+.70)*j/38;lt=V((i*.13,j*.163,3.79))
   scale=1.019+.174*perlin(lt)+.093*perlin(lt*3.5)+rnd(-.019,.019)
   row.append(p+s*r*cos(theta)*scale+Z*h*sin(theta)*scale)
  rows.append(row)
 for i,(row,nxt) in enumerate(zip(rows,rows[1:])):
  strip(row,nxt,material[0],True)
  strip([row[0],row[-1]],[nxt[0],nxt[-1]],'shale')
  if i%3==0:
   for j in (3,9,16,25,34):
    p=row[j]-Z*rnd(.16,.47)
    rock(p,rnd(.281,.648),rnd(.27,.656),rnd(.54,1.01),choice(material))
 for idx in [0,-1]:
  p,f,s,u=pose(ts[idx],False)
  for j in range(16):
   theta=j*pi/15;c=p+s*(r+.52)*cos(theta)+Z*(h+.69)*sin(theta)
   rock(c-Z*.99,1.06,1.24,2.27,choice(stone_palette))
   if j%3==0:drape(c+Z*.082+f*(-1 if idx==0 else 1),rnd(.55,1.57),.45)
def falls(p,w,h,axis=X,normal=-Y):
 p=V(p)
 for i in range(int(w*8.6)):
  x=rnd(-w*.5,w*.5);y=rnd(.01,.49)
  width=rnd(.02,.241)
  matname=choice(['spray','sheet','stream','sheet'])
  aa=[];bb=[]
  drift=rnd(.124,.192)
  for t in np.linspace(0,1,27):
   q0=p+x*axis+Z*h*(1-t*t)+normal*(y+t*h*drift)+axis*rnd(-.05,.05)*(.3+t)
   aa.append(q0);bb.append(q0+axis*width*(.68+t*rnd(.8,1.26)))
  strip(aa,bb,matname,True)
  for k in range(5):
   a=aa[-1]+normal*rnd(-.52,1.48)+axis*rnd(-.27,.32)+Z*rnd(-.09,.55)
   rad=rnd(.025,.134)
   ball(a,(rad*.87,rad,rad*1.21),'spray',6,.15)
def retired_rim(width,depth):
 group('Landscape')
 for i in range(60):
  a=i*tau/60;r=rnd(1.19,1.68)
  p=V((cos(a)*width*r,sin(a)*depth*r,-9))
  ht=rnd(11,23)
  rock(p,rnd(21,38),rnd(22,31),ht,choice(['moss','grass','grass']))
  for j in range(14):
   x=p+V((rnd(-19,19),rnd(-16,16),rnd(9,ht-.3)))
   forest(x,rnd(7,22),K==2 and i%2==0)
def rim(width,depth):
 group('Landscape')
 # A continuous height field tapers to ground at the track and waterway.
 n=289;step0=1.55;mid=n//2;halo=13;field=np.full((n,n),10000.)
 for x,y,z in coords[::5]:
  ix=round(float(x)/step0)+mid;iy=round(float(y)/step0)+mid
  sl=np.s_[iy-halo:iy+halo+1,ix-halo:ix+halo+1]
  ys,xs=np.mgrid[iy-halo:iy+halo+1,ix-halo:ix+halo+1]
  field[sl]=np.minimum(field[sl],((xs-mid)*step0-x)**2+((ys-mid)*step0-y)**2)
 field=np.sqrt(field);heights=np.zeros((n,n))
 verts=[];faces=[]
 for i in range(n):
  for j in range(n):
   x=(j-mid)*step0;y=(i-mid)*step0
   a=V((x*.033,y*.033,1.75))
   h1=perlin(a);h2=perlin(a*3.17);h3=perlin(a*.39)
   r1=sqrt((x/width)**2+(y/depth)**2)
   rise=ease((r1-.82)*1.5)
   h0=(2.15+2.85*h1+.87*h2+perlin(a*9.31)*.34+rise*(6+12*h3+6*h1))*ease((field[i,j]-(2.21 if K==2 else 3.91))/10)
   if K==2:
    for bx,by,bw in [(-11,-9,5),(7,-33,4.8),(-28,-15,3),(35,-1,2)]:
     if abs(y-by)<17 and abs(x-bx)<17:h0*=ease((sqrt(((x-bx)*.71)**2+(y-by+3)**2)-bw-2)/4.4)
   h0=max(-.3,h0)-.098
   heights[i,j]=max(0,h0);verts.append((x,y,h0))
   k=i*n+j
   if i and j:faces.append((k-n-1,k-n,k,k-1))
 mesh(verts,faces,'grass',True)
 for k in range(3050):
  a=rnd(0,tau);r=rnd(.85,2.33)
  x=round(cos(a)*width*r/step0);y=round(sin(a)*depth*r/step0)
  if abs(x)>=mid-1 or abs(y)>=mid-1:continue
  z=heights[mid+y,mid+x]
  p=V((x*step0,y*step0,z-.37))
  if field[mid+y,mid+x]<6:continue
  if y<-29 and x>0 and r<1.55 and abs(x*.9+y)<43:continue
  forest(p,rnd(6.7,25.5) if r>1.12 else rnd(4.73,13.2),K==2 and k%6<2)
 for k in range(920):
  x=round(rnd(-width,width)/step0);y=round(rnd(-depth,depth)/step0)
  z=heights[mid+y,mid+x]
  if field[mid+y,mid+x]<5:continue
  p=V((x*step0,y*step0,z-.12))
  if k%7==0:forest(p,rnd(3.71,9.8),k%3==2)
  else:fern(p,rnd(.73,2.86))
def groundcover():
 # Coverage tightly follows the shoulder of each path, scatter outside clearance
 group('Landscape')
 for i,t in enumerate(road(0,L,1.038)):
  p,f,s,u=pose(t,False)
  if K==2 and (D(312)<t<D(389) or D(3)<t<D(42)):continue
  if K==4 and D(210)<t<D(297):continue
  for j in [-1,1]:
   r=rnd(.24,1.287)
   x=top(p+s*j*(r+rnd(1.75 if K==2 else 3.33,4.32 if K==2 else 5.4)),.005)
   if not safe(x,r+(1.7 if K==2 else 3.09),3):continue
   rock(x,r,r*rnd(.62,1.263),rnd(.41,1.44)*r,choice(['mud','moss','ochre' if K==2 else 'stone']))
   if i%2==0:fern(x+Z*r*.49,rnd(.72,1.79))
   if i%5==1:
    for k in range(5):
     y=x+V((rnd(-.9,1.3),rnd(-1.8,1.13),0))
     rock(y,.23,.19,.18,choice(['basalt','stone','moss']))
 for i in range(0):
  x=V((rnd(-86,86),rnd(-72,74),-.24));r=rnd(3.1,11.2);h=rnd(.82,4.41)
  if not safe(x,r+2.43,h+2):continue
  rock(x,r,r*.963,h,choice(['grass','moss','dirt']))
  for i in range(4):fern(x+Z*.814*h+V((rnd(-3,3),rnd(-3,3),0)),rnd(1.64,3.1))
def waters():
 for m,c,glow in [('spray','d5e6df',.12),('sheet','a9ccd2',.02)]:mat(m,c,.27,.082,glow)
 for name0 in ('river','stream','foam','spray','sheet'):
  nt=mats[name0].node_tree;n=nt.nodes;f=nt.links.new
  for node in list(n):
   if node.type not in ['OUTPUT_MATERIAL','BSDF_PRINCIPLED']:n.remove(node)
  bs=n['Principled BSDF'].inputs
  white=name0 in ('foam','spray','sheet');fall=name0 in ('sheet','spray')
  tc=shader(nt,'TexCoord');mp=shader(nt,'Mapping')
  mp.inputs['Scale'].default_value=(4.73,4.73,.55) if fall else (1,1,.6)
  f(tc.outputs['Object'],mp.inputs[0])
  for frame in [1,total*fps]:
   mp.inputs['Location'].default_value=tuple((Z*4.76 if fall else V((.289,.167,.051)))*frame/fps)
   mp.inputs['Location'].keyframe_insert('default_value',frame=frame)
  def texture1(scale,d):
   ns=shader(nt,'TexNoise');ns.inputs['Scale'].default_value=scale;ns.inputs['Detail'].default_value=d;ns.inputs['Roughness'].default_value=.57
   f(mp.outputs[0],ns.inputs[0]);return ns.outputs[0]
  h=texture1((6.21 if name0=='foam' else 2.73) if white else 2.14,4);r=texture1(13,2)
  c=shader(nt,'ValToRGB');f(h,c.inputs[0])
  keys=(['408589','a7c1c1','edffff'] if white else (['063a3d','157374','bbded6'] if K==4 else ['1c5c4b','368369','c9eee9']))
  curve=c.color_ramp;curve.elements.new(.65 if not white else .49)
  for el,pos,hexval in zip(curve.elements,[.285,.641,.749] if not white else [.28,.47,.67],keys):el.position=pos;el.color=color(hexval)
  f(c.outputs[0],bs['Base Color']);bs['Coat Weight'].default_value=.48 if not white else .081;bs['IOR'].default_value=1.333
  bs['Coat Roughness'].default_value=.071 if not white else .221;bs['Metallic'].default_value=.096 if not white else .023
  bs['Roughness'].default_value=.166 if not white else .367
  bs['Emission Strength'].default_value=.051 if not white else .098;f(c.outputs[0],bs['Emission Color'])
  prev=None
  for g,st,di in [(r,.28,.011),(h,.48,.14 if fall else .085)]:
   b=shader(nt,'Bump');b.inputs['Strength'].default_value=st;b.inputs['Distance'].default_value=di;f(g,b.inputs['Height'])
   if prev:f(prev,b.inputs['Normal'])
   prev=b.outputs[0]
  f(prev,bs['Normal']);f(prev,bs['Coat Normal'])
  if white:
   edge=shader(nt,'MapRange');edge.inputs[1].default_value=.31 if fall else .412;edge.inputs[2].default_value=.637
   f(h,edge.inputs[0])
   tr=shader(nt,'BsdfTransparent');mix=shader(nt,'MixShader');f(edge.outputs[0],mix.inputs[0]);f(tr.outputs[0],mix.inputs[1]);f(n['Principled BSDF'].outputs[0],mix.inputs[2]);f(mix.outputs[0],n['Material Output'].inputs[0])
   if name0=='foam':
    attr=shader(nt,'Attribute');attr.attribute_name='wash'
    mult=shader(nt,'Math');mult.operation='MULTIPLY';f(attr.outputs['Fac'],mult.inputs[0]);f(edge.outputs[0],mult.inputs[1]);f(mult.outputs[0],mix.inputs[0])
  for i,no in enumerate(list(n)[2:]):no.location=(-1250+i%4*247,540-i//4*421)
waters()
