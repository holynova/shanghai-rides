# ETFE cushion seams, frame nodes, low level plaza reflections
mat('moire','173862',.23,.37,.09,.522,.39,.004)
mat('iceGlass','194d72',.135,.51,.14)
mat('screen','06192e',.115,.36,.19)
mat('stripBlue','4deaff',.21,.14,3.1)

mat('guide','138bff',.25,.23,1.15)
mat('reflect','162b46',.158,.41,.024,1.4,.34,.012)
for name0,cold,hot,glow in [('aqua','1555b7','a9edff',.69),('veil','184dc3','88ceff',.57)]:
 m=mats[name0];nt=m.node_tree;f=nt.links.new;bs=nt.nodes['Principled BSDF'].inputs
 geo=shader(nt,'LayerWeight');geo.inputs[0].default_value=.37;geo.location=(-760,130)
 ramp=shader(nt,'ValToRGB');f(geo.outputs['Facing'],ramp.inputs[0]);ramp.location=(-518,130)
 for a,b in zip(ramp.color_ramp.elements,[cold,hot]):a.color=color(b)
 f(ramp.outputs[0],bs['Base Color']);f(ramp.outputs[0],bs['Emission Color'])
 bs['Emission Strength'].default_value=glow;bs['Roughness'].default_value=.245;bs['Coat Weight'].default_value=.41;bs['Coat Roughness'].default_value=.18
group('Canopy')
for j in range(17):
 a=j/8-1
 for i in range(33):
  p=sail(i/32,a)
  if i%2==0:
   pipe(p-Z*.395,p+Z*.255,.184 if j%2 else .31,'alloy',12)
   ring(p-Z*.27,Z,.286 if j%2==0 else .194,.033,'arcEdge',12)
  if i<32 and j%4==0:
   b=sail((i+.5)/32,a)-Z*1.47
   for k in [-1,1]:
    pipe(b,sail((i+.5+.5*k)/32,a)-Z*.181,.078,'silver',10)
 if j%4==0:
  c=[sail(g,a)-Z*1.46 for g in np.linspace(0,1,85)]
  tube(c,.152,'alloy',14)
  tube([p-Z*.137 for p in c],.056,'cyan')
 if j==0 or j==16:
  for i in range(32):
   p=sail((i+.5)/32,a)-Z*.75
   panel(p,p-Z*12,2.6,.34,217,'3575ff')
for j in [-1,1]:
 v=j*.99
 a=[sail(t,v)for t in np.linspace(0,1,93)]
 for y,z,r,c in [(1.24,.07,.24,'silver'),(1.393,.145,.124,'ice'),(1.16,-.34,.192,'cobalt'),(1.112,-.68,.228,'alloy'),(1.23,-.817,.105,'stripBlue')]:
  tube([p+C*j*y+Z*z for p in a],r,c,14)
 for m,p in enumerate(a):
  pipe(p,p+C*j*1.13-Z*.71,.068,'silver')
  if m%6==3:ball(p+C*j*1.39,(.146,.146,.15),'lit')
group('Landscape')
for y in [-64,66]:
 for i in range(39):
  x=i*3.5-4
  slab(x,y,.215,3.463,10,.112,'pave')
  for h in [1,-1]:
   slab(x,y+h*4.86,.328,3.49,.2,.15,'steel')
   slab(x,y+h*4.86,.429,3.47,.16,.044,'guide')
  if i%2:
   b=bld(x,y+(-5 if y<0 else 5),.26)
   pipe(b,b+Z*3.12,.144,'alloy',12,.091)
   for sign in [-1,1]:
    a=b+Z*3.06;a1=a+Z*.61+A*sign*1.03
    pipe(a,a1,.088,'silver');pipe(a-Z*.059,a1-Z*.059,.056,'lit')
   light(b+Z*2.95,122,'ffcb89',1.25)
for radius in [33.5,40,47]:
 for i in range(42):
  arc=[bld(70+radius*cos(a),-6+radius*sin(a),.288)for a in np.linspace(-1.37+.064*i,-1.37+.064*i+.056,7)]
  tube(arc,.052,'guide',8)
for i in range(78):
 a=-1.3+.033*i
 def arc(r,z,x=a):return bld(70+r*cos(x),-6+r*sin(x),z)
 for r,r2,z,c in [(53,62,.268,'reflect'),(52.8,53,.51,'panel'),(62,62.38,.46,'panel'),(62,62.12,.55,'cyan')]:
  mesh([arc(r,z),arc(r2,z),arc(r2,z,a+.033),arc(r,z,a+.033)],[(0,1,2,3)],c)
 if i%5==0:
  p=arc(54,.2)
  pipe(p,p+Z*.63,.16,'iceGlass',14);ring(p+Z*.59,Z,.171,.042,'stripBlue')
  light(p+Z*.69,89,'26a4ff',.33)
for i in range(29):
 y=-54+3.6*i
 if not safe(bld(14.15,y,8),4.15,17):continue
 slab(14.434,y,7.14,.16,3.521,11.86,'iceGlass')
 for z in [1.5,4.5,7.5,10.5,13.5]:slab(14.629,y,z,.215,3.61,.126,'silver')
 for n in range(7):slab(14.819,y-1.58+.501*n,7.3,.581,.05,11.5,'alloy' if n%3 else 'arcEdge')
for i in range(173):
 a=rnd(0,tau)
 forest(bld(cos(a)*rnd(151,208),sin(a)*rnd(82,183),.1),rnd(12,31),i%4==3)
group('Tunnel')
# Recessed lighting and panel modules around the launch corridor
for a1,a2 in [(859,922.9),(.03,11),(707,752),(762,847)]:
 for j in [-1,1]:
  x=2.917*j
  profile(D(a1),D(a2),[(x,-.76),(x,2.55),(x*.568,3.92),(0,3.92)],'moire')
  for z0,x0,r,c in [(.14,2.72,.122,'alloy'),(.47,2.73,.043,'ice'),(.78,2.76,.032,'arcEdge'),(2.36,2.77,.093,'guide'),(2.52,2.812,.046,'underlight'),(3.63,1.52,.073,'arcEdge'),(3.65,.44,.036,'stripBlue')]:
   rail(D(a1),D(a2),j*x0,z0,r,c,10)
  for n,t in enumerate(road(D(a1),D(a2),1.161)):
   p,f,s,u=pose(t);a=p+s*j*2.85+u*1.58
   cube(a,(.041,1.005,1.44),'iceGlass' if n%4 else 'carbon',(s,f,u))
   for k in range(3):
    b=a-f*.39+u*(.5-k*.157)-s*j*.075
    beam(b,b+f*.28-u*.354,.046,'guide' if n%5 else 'cobalt')
   for v in [-1,1]:bolt(a+u*v*.627+f*.392-s*j*.048,-s*j,.045)
   if n%3==0:
    panel(a-s*j*.25,p+u,1.88,.53,28,'208aff')
    cube(p+s*j*1.09+u*3.803,(.584,1.02,.036),'alloy',(s,f,u))
for i in range(40):
 for j in [-1,1]:
  y=-57+2.85*i
  p=bld(-83 if j<0 else 11.75,y,14)
  if j>0 and not safe(p,4):continue
  for z0 in [4,10,16,22,28]:
   if rnd(0,1)<.3:continue
   h=rnd(3.3,5.8)
   slab(-83 if j<0 else 11.75,y,z0,.15,2.71,h,'moire')
   for k in range(6):slab(-82.9 if j<0 else 11.65,y-.6+rnd(-.2,.2),z0-h*.42+.147*k,.052,rnd(.163,1.53),.052,'guide' if i%3 else 'underlight')
for j in [-1,1]:
 for y in [-58.5,56]:
  for z0 in [2,6,17,26]:
   for x in range(-80,9,6):
    slab(x,y,z0,5.86,.4,.21,'underlight')
    slab(x,y,z0+.12,4.75,.42,.046,'guide')
for n,t in enumerate(road(D(239),D(701),3.21)):
 p,f,s,u=pose(t)
 for j in [-1,1]:
  a=p+s*j*3.51
  if not safe(a,2.72,p.z+4,p.z-1.76):continue
  c='coral' if 479<at(t)<599 else 'guide'
  if n%6 in (1,2,3,4):
   cube(a+u*1.21,(.213,2.99,4.96),'moire',(s,f,u))
   cube(a+u*1.48-s*j*.149,(.17,2.77,2.43),'iceGlass',(s,f,u))
   for h in [.21,2.63,2.81]:
    cube(a+u*h-s*j*.234,(.046,2.88,.049),c,(s,f,u))
   if n%3==0:
    for y in range(6):
     b=a+f*(y-2.5)*.39+u*1.1-s*j*.272
     beam(b-f*.16-u*.36,b+f*.12+u*.38,.071,c)
  if n%6==5:panel(a+u*2,p+u*.82,2.4,1.34,487,'f65413' if c=='coral' else '3c7bff')
group('Track')
for i,t in enumerate(road(0,L,7.5)[:-1]):
 p,f,s,u=pose(t);a=p-u*.73
 if not safe(a,2.88,a.z-2.3):continue
 b=top(a,.19)
 flange(b+Z*.726,Z,.326,'gun',8)
 flange(a-Z*.432,Z,.312,'galvanized',6)
 if a.z>9:flange(a.lerp(b,.56),Z,.313,'alloy',6)
 for c,k in circle(8):
  bolt(b+Z*.609+V((c*.538,k*.538,0)),Z,.05,'trim',False)
group('Landscape')
for i in range(1320):
 a=rnd(0,tau);p=bld(cos(a)*rnd(138,260),sin(a)*rnd(94,206),0)
 if p.dot(A)>88 and p.dot(C)<0:continue
 forest(p,rnd(12,34),i%4==0)
for a0,b0 in [(28,67),(-43,76),(-77,-68)]:
 for i in range(15):
  p=bld(a0+i*3.86,b0,0)
  pipe(p,p+Z*6.05,.197,'silver')
  slab(a0+i*3.86,b0,6.11,3.894,11,.32,'panel')
  for j in (-1,1):
   slab(a0+i*3.86,b0+j*5.4,5.91,3.88,.22,.095,'stripBlue')
   slab(a0+i*3.86,b0+j*4.7,4.81,3.768,.24,1.89,'iceGlass')
   if i%3==0:panel(p+Z*5.6,p,3,2,590,'ffc291')
for i in range(68):
 x,y=rnd(-215,148),rnd(92,237)
 if i%2:x,y=rnd(-237,-119),rnd(-84,97)
 w=rnd(9,29);h=rnd(6,23)
 slab(x,y,h/2,w,14,h,'carbon')
 for k in range(int(h/3)):
  for j in range(int(w/2)):
   if rnd(0,1)<.44:continue
   slab(x-w*.5+1.5+j*1.97,y-7.041,1.8+k*3,1.19,.06,1.1,choice(['warm','underlight','arcEdge','lit']))
 for j in range(4):slab(x+j*1.715-w*.4,y,h+.47,1.52,6,.94,'alloy')
for k in range(7):
 for j in [-1,1]:
  arc=[bld(71+(28+k*.58)*cos(g),-3+(28+k*.58)*sin(g),.218+.167*k) for g in np.linspace(.43 if j>0 else -2.24,1.68 if j>0 else -1.52,51)]
  strip(arc,[p+Z*.173 for p in arc],'silver')
  strip([p+Z*.17 for p in arc],[p+Z*.17+(p-bld(71,-3,p.z)).normalized()*.593 for p in arc],'pave')
  if k in [0,3,6]:tube([p+Z*.144 for p in arc],.036,'arcEdge')
for x in [68,74,80,86,92,98]:
 for y in [32,37,42]:
  p=bld(x,y,.356)
  if safe(p,4.6,8):
   pipe(p-Z*.21,p+Z*.67,2.26,'alloy',36,2.42)
   pipe(p+Z*.67,p+Z*.715,2.29,'dirt',36)
   ring(p+Z*.65,Z,2.4,.059,'cyan',36)
   forest(p+Z*.683,rnd(5,9),False)
# Saddle, nested wheel rims, headstock and illuminated segmented instruments
for car in cars:
 group(car.name)
 for sign in [-1,1]:
  x=sign*.476
  for y in (-.863,.862):
   a=V((x,y,.523))
   for j in [-1,1]:
    for radius,rm,c in [(.255,.012,'chrome'),(.39,.013,'gun'),(.144,.02,'iceGlass')]:
     ring(a+X*j*.201,X,radius,rm,c,32)
    for k,l in circle(6):bolt(a+X*j*.204+(Y*k+Z*l)*.154,X*j,.023,'trim',False)
    pipe(a+X*j*.199,a+X*j*.215,.117,'carbon',24)
    ring(a+X*j*.221,X,.073,.008,'guide',24)
  rounded((x,-.294,.792),(.459,.697,.14),'leather',.15)
  for k in range(7):
   rounded((x,-.533+.08*k,.87),(.39-.02*abs(k-3),.077,.046),'pads',.025)
  for j in [-1,1]:
   p=V((x+j*.315,.703,1.17))
   grip(p+Y*.012,p-Y*.216,.054,'rubber',14)
   pipe(p+Y*.01,p+Y*.064,.071,'gun',24)
   ring(p+Y*.018,Y,.067,.005,'stripBlue')
   pipe(p-Y*.221,p-Y*.244,.051,'carbon',20)
   bolt(p-Y*.244,-Y,.025)
   tube([p+Y*.031,p+Y*.052+X*j*.063,p-Y*.115+X*j*.086-Z*.031,p-Y*.188+X*j*.081-Z*.043],.014,'chrome')
   rounded(p-X*j*.093+Y*.043,(.118,.107,.118),'carbon',.029)
   for k in range(3):cube(p-X*j*.095+Y*.041+Z*.061+Y*(k-1)*.026,(.06,.011,.007),'coral' if k==0 and j==1 else 'guide')
   tube([p+Y*.064-Z*.04,p+Y*.172-Z*.143,p+Y*.15-Z*.265,p-Y*.09-Z*.351],.017,'black')
   for r,h,m in [(.248,.911,'gun'),(.259,.937,'silver'),(.269,.954,'guide')]:
    tube([V((x+j*(r+.046*cos(v*pi)),.281+.767*v,h+.143*sin(pi*v)))for v in np.linspace(0,1,14)],.018,m)
   for h in range(4):bolt((x+j*.297,.433+.136*h,.929),X*j,.017)
  a=V((x,.749,1.206))
  for rr,z0,m in [(.209,.001,'gun'),(.192,.012,'trim'),(.184,.018,'carbon'),(.168,.023,'screen')]:
   pipe(a-Z*.031,a+Z*z0,rr,m,56)
  for rr,ww,cc in [(.188,.006,'stripBlue'),(.162,.004,'guide'),(.106,.0024,'arcEdge'),(.084,.003,'chrome'),(.067,.004,'stripBlue'),(.045,.003,'iceGlass')]:
   ring(a+Z*.028,Z,rr,ww,cc,64)
  for k in range(48):
   angle=tau*k/48;e=X*cos(angle)+Y*sin(angle);d=Z.cross(e)
   if k%12<11:cube(a+e*.132+Z*.027,(.026 if k%4 else .038,.008,.004),'stripBlue' if k<29 else 'underlight',(e,d,Z))
   if k%8==0:bolt(a+e*.199+Z*.011,Z,.007,'chrome',False)
  ball(a+Z*.028,(.043,.043,.01),'iceGlass',16)
  ring(a+Z*.033,Z,.032,.002,'arcEdge')
  for h in [-1,1]:
   p=V((x+h*.165,-.822,1.071))
   beam(p,p+Y*.522-Z*.077,.059,'gun')
   rounded(p+Y*.412-Z*.052,(.151,.422,.141),'leather',.046)
   bolt(p+Z*.04,Z,.026,'trim')
  for j in [-1,1]:
   p=V((.67*sign,.691*j,.177))
   pipe(p-X*.053,p+X*.053,.116,'tyre',20)
   pipe(p+X*sign*.051,p+X*sign*.081,.081,'galvanized',16)
   bolt(p+X*sign*.083,X*sign,.035,'gun')
