exec(Path('src/coaster.py').read_text())
motion([(0,24),(34,26.5),(110,16),(183,23),(270,18),(312,16),(390,19),(590,18),(650,20),(703,18),(751,11),(799,8),(853,7),(874,5),(883,8),(923,24)],869)
plinth(194,183)
build_track()
mat('cobalt','1848ae',.28,.3,.51);mat('cyan','0a8fff',.29,.41,2.4);mat('silver','abcdf9',.28,.5,.15)
mat('shell','162a51',.36,.55,.04);mat('veil','347cbd',.43,.22,.51);mat('aqua','86c5ee',.37,.2,.52)
mat('asphalt','0a1222',.43,.27,0,.17,.27,.04)
A=V((.83205,-.5547,0));C=Z.cross(A)
def bld(x,y,z):return A*x+C*y+Z*z
def slab(x,y,z,w,d,h,m):cube(bld(x,y,z),(w,d,h),m,(A,C,Z))
group('Landscape')
cube((0,0,.078),(1850,1850,.14),'asphalt')
for r in range(8,86,6):
 ring(bld(66,-2,.168),Z,r,.049,'silver',84)
for i in range(160):
 a=rnd(0,tau);p=bld(rnd(110,160)*cos(a),rnd(102,135)*sin(a),0);forest(p,rnd(6,17),i%3==1)
for x in [25,56,79,95,119]:
 for y in [-56,58]:
  p=bld(x,y,0)
  ball(p,(15,11,1.15),'shell',18)
  pipe(p,p+Z*1.4,6,'alloy',28,6.42)
  ring(p+Z*1.4,Z,6.34,.132,'ice')
  for i in range(4):forest(p+A*rnd(-4,4)+C*rnd(-4,4)+Z*1.25,rnd(3.2,9.4))
  light(p+Z*2.1,480,'578fff',2)
for y in [-43,47]:
 for x in range(21,119,8):
  p=bld(x,y,.1);pipe(p,p+Z*4.1,.09,'silver')
  pipe(p+Z*4.1,p+Z*5.56,.15,'ice')
  light(p+Z*4.55,190,'88d5ff',1.4)
group('Shell')
slab(-36,-1,31,100,118,1.2,'shell')
for y in [-60,58]:
 slab(-36,y,15,100,1.15,31,'shell')
 for z in [1,3,23,28,28.5]:slab(-36,y*1.013,z,100,.24,.17,'cyan')
slab(-85,-1,15,1,118,31,'shell')
for y in np.arange(-59,58,2):
 for z in range(1,31,2):
  p=bld(13,y,z)
  if safe(p,4,z+3.5,z-3.5):slab(13,y,z,1,2.01,2.01,'shell')
for x in [-81,12]:
 for y in np.arange(-56,58,9):
  slab(x,y,31.9,8,7,.51,'alloy')
for z in [1,26,28,28.65,30]:slab(13.55,-1,z,.2,118,.28,'cyan')
for y in np.arange(-56,12,5):
 slab(13.72,y,14,.35,1.72,19,'alloy')
 slab(14,y,17,.17,.17,10,'ice')
for y in np.arange(-54,56,5):slab(-36,y,31.7,96,.21,.17,'cobalt')
# curved long-span luminous canopy with two slanted cable families
group('Canopy')
def sail(u,v):
 w=27+13*sin(pi*u)+6*u
 x=13+102*u+v*(6-11*u)-8*v*v*sin(pi*u)
 y=18-28*u+v*w
 z=27+11*u+4*sin(3*pi*u-.4)-v*v*(12-5*u)+v*3.7*cos(pi*u*1.4)+4.6*sin(pi*u)
 return bld(x,y,z)
for i in range(32):
 for j in range(16):
  a=i/32;b=j/8-1
  corners=[sail(a+du/32,b+dv/8) for du,dv in [(0,0),(1,0),(1,1),(0,1)]]
  m='veil' if (i+j)%7<3 else 'aqua'
  dd=5;pts=[];faces=[]
  for iv in range(dd+1):
   for iu in range(dd+1):
    h=iu/dd;k=iv/dd
    pt=sail(a+h/32,b+k/8)+Z*(.37*(sin(pi*h)*sin(pi*k))**.64)
    l=len(pts);pts.append(pt)
    if iv and iu:faces.append((l-dd-2,l-dd-1,l,l-1))
  mesh(pts,faces,m,True)
  for k in [0,1]:
   if (i+j)%2==k:
    pipe(corners[k]-Z*.12,corners[k+2]-Z*.12,.127,'silver')
    if i%4==j%4:pipe(corners[k]-Z*.29,corners[k+2]-Z*.29,.069,'ice')
for j in range(17):
 a=j/8-1
 pts=[sail(u,a)for u in np.linspace(0,1,75)]
 tube(pts,.199 if j%4==0 else .102,'silver')
 tube([p+Z*.19 for p in pts],.046,'ice' if j%4==0 else 'arcEdge')
 tube([p-Z*.244 for p in pts],.078,'arcEdge')
for i in range(17):
 u=i/16
 pts=[sail(u,vv)for vv in np.linspace(-1,1,35)]
 tube(pts,.126,'ivory',14)
 tube([p+Z*.16 for p in pts],.053,'ice' if i%4==0 else 'veil')
 if i%4==0:
  for j in [-1,1]:
   p=sail(u,j)
   if not safe(p,4):continue
   b=top(p,0)
   pipe(b,p,.46,'silver',12,.245)
   pipe(b+Z*p.z*.45,sail(u,j*.67),.3,'silver',12,.12)
   light(p-Z*4.5,5200,'4da6ff',4)
for u in [.2,.52,.82]:
 for j in [-.52,.52]:light(sail(u,j)-Z*3.8,8200,'64c6ff',4)
group('Tunnel')
mat('underlight','064089',.26,.26,.91)
if True:
 for x in range(-75,11,5):
  slab(x,-1,.22,.047,112,.041,'cobalt')
 for y in range(-55,57,5):slab(-36,y,.22,94,.046,.044,'cobalt')

for t in road(D(241),D(914),8):
 p,f,s,u=pose(t)
 a=at(t)
 if 696<a<857:continue
 for j in [-1,1]:
  pt=p+s*(3.8*j)
  if not safe(pt,2.45,p.z+5,p.z-3):continue
  tube([offset(t+b,j*3.78,2.8+sin(b*.4)*.08) for b in np.linspace(-2.4,2.4,11)],.052,'cyan' if a<477 or a>610 else 'coral')
 if int(t/8)%3==0:light(p+u*2.9,610,'299aff' if a<475 or a>603 else 'ff4910',1.46)
for i,a in enumerate([259,309,365,423,493,546,602,668]):
 for delta in [-1.8,0,1.8]:
  d=D(a)+delta;p,f,s,u=pose(d);m='ice' if i not in [2,4,5] else 'coral'
  pts=[p+s*x+u*z for x,z in [(-2.08,-.7),(-2.08,2.85),(-1.33,3.61),(1.33,3.61),(2.08,2.85),(2.08,-.7)]]
  tube(pts,.206,'alloy')
  tube([x-f*.19 for x in pts],.097,m if delta==0 else 'cyan')
  if delta==0:light(p+u*2.24,360,'57d4ff' if m=='ice' else 'ff6114',1)
for a1,a2 in [(860,922),(0,14),(712,748)]:
 for j in [-1,1]:
  rail(D(a1),D(a2),j*2.42,.5,.069,'arcEdge')
 for t in road(D(a1),D(a2),2.35):
  p,f,s,u=pose(t)
  pts=[p+s*x+u*z for x,z in [(-2.8,-.55),(-2.8,2.5),(-1.6,3.73),(1.6,3.73),(2.8,2.5),(2.8,-.55)]]
  tube(pts,.158,'gun')
  tube([v-f*.157 for v in pts],.024,'underlight')
  if int(t)%5<2:light(p+u*2.56,145,'4ca3ff',1.25)
for t in road(D(790),D(839),2):
 p,f,s,u=pose(t)
 for j in [-1,1]:cube(p+s*j*2.82,(3,2.1,.32),'alloy',(s,f,u))
for t in range(39,228,15):
 p,f,s,u=pose(D(t));light(p+u*2.85,550,'a1cfff',1.4)
group('Highlight')
for j in [-1,1]:
 rail(D(27),D(225),j*.54,.169,.17,'warm')
 rail(D(863),L,j*.54,.165,.162,'coral')
for i in range(7):
 cars.append(pivot('Lightcycle %02d'%(i+1)))
 cube((0,0,.235),(1.64,2.29,.315),'black')
 for j in [-1,1]:
  x=j*.476
  for y in [-.863,.862]:
   p=V((x,y,.523));pipe(p-X*.163,p+X*.163,.418,'black',44)
   for sign in [-1,1]:
    ring(p+X*sign*.177,X,.32,.058,'ice',24)
    pipe(p,p+X*sign*.2,.213,'alloy',18)
  ball((x,.528,.78),(.371,.705,.412),'silver',34)
  ball((x,.79,.944),(.333,.45,.282),'black',38)
  ball((x,-.276,.67),(.29,.476,.161),'rubber',26)
  ball((x,-.815,.942),(.33,.409,.302),'alloy',24)
  ring((x,-.87,1.186),Z,.196,.038,'ice',18)
  for h in [-1,1]:
   tube([(x+h*.265,-.92,1.06),(x+h*.345,-.39,.667),(x+h*.34,.4,.683),(x+h*.277,.844,.948)],.048,'cyan')
   tube([(x+h*.153,.773,1.133),(x+h*.32,.746,1.175),(x+h*.315,.54,1.17)],.038,'steel')
   pipe((x+h*.315,.703,1.17),(x+h*.315,.51,1.17),.052,'rubber')
  ring((x,.743,1.186),Z,.176,.025,'black',40)
  for l in range(5):cube((x,.94+l*.055,1.125-l*.035),(.24-.025*l,.023,.027),'cyan')
def position(t):
 if t<6:return D(30+32*t)
 if t<18:return ride((t-6)*3.25)
 if t<23:return D(146+(t-18)*5.35)
 if t<end:return ride(t-start)
 return D(78+(t-end)*24)
def cine(t,d):
 p,f,s,u=pose(d)
 if t<6:return bld(155-3*t,-111+6*t,89-5.4*t),bld(52,0,17),31
 if t<18:
  a=(t-6)/12;return bld(120-138*a,-163+24*a,204+44*a),bld(10,0,10),32
 if t<23:return p+f*(5.7-(t-18)*.43)+s*3.33+u*2.24,p-f*1.15+u*.79,37
 if t<end:return driver(t,d)
 return bld(111,-72+(t-end)*3.98,23+(t-end)*1.32),bld(64,0,22),26
landmarks=[(D(889),'直线发射段'),(D(129),'穹顶外弯'),(D(327),'室内叠层区')]

group('Tunnel')
for t in road(D(757),D(860),4):
 p,f,s,u=pose(t)
 for j in [-1,1]:
  cube(p+s*j*2.67+u*1.53,(.16,.16,3.12),'alloy',(s,f,u))
  cube(p+s*j*2.56+u*1.96,(.07,.12,2.39),'cyan',(s,f,u))
 cube(p+u*3.1,(5.53,.22,.17),'silver',(s,f,u))
 cube(p+u*2.99,(4.53,.16,.074),'ice',(s,f,u))
 light(p+u*2.6,330,'78baff',1.3)
for j in [-1,1]:
 rail(D(754),D(861),j*1.55,.2,.06,'cyan')
 rail(D(754),D(861),j*2.6,2.9,.066,'ice')
group('Highlight')
for x in [-58,10,67]:light((x,0,56),74000,'d2e4ff',22)
exec(Path('src/lightcycle_details.py').read_text(encoding='utf8'))
