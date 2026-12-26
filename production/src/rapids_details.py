mat('harness','253740',.54,.072,0,128,.298,.0019)
mat('webbing','dfa629',.424,.056,0,94,.354,.0015)
mat('mooring','b48a59',.59,.056,0,55,.354,.0119)
mat('wrap','152129',.414,.082,0,68,.354,.002)
mat('buckle','d05c22',.278,.24)
mat('wax','d9480d',.38,.056,0,166,.258,.0026)
mat('splash','c7e8ef',.133,.102,.214)
group('Water')
for i in range(1443):
 t=rnd(D(76),L-2.9);p,f,s,u=pose(t)
 fast=(D(280)<t<D(343) or D(452)<t<D(534) or D(152)<t<D(189))
 side=rnd(1.91 if not fast else .36,2.95)*choice([-1,1])
 length=rnd(.6,4.4);a=rnd(0,tau);w=rnd(.138,.565)
 aa=[];bb=[]
 for j in range(15):
  g=j/14;wave=sin(g*pi)
  y=side+.123*sin(a+g*4.8);t0=t+length*g
  z=.036*sin(3*t0+y*1.4)+.028*cos(4*t0-3*y)+.053*sin(1.6*t0+.1*y)+.029
  pt=offset(t0,y,z+wave*(.069 if fast else .021))
  aa.append(pt)
  bb.append(pt+s*w*wave*rnd(.36,1.314)+Z*rnd(.017,.068)*wave)
 cc=[p.lerp(q0,.5)for p,q0 in zip(aa,bb)]
 strip(aa,cc,'foam',True)
 strip(cc,bb,'foam',True)
 if fast and i%3==0:
  a0=aa[6]
  for d0 in range(18):
   r0=rnd(.005,.028);a=a0+s*rnd(-.29,.29)+f*rnd(-.49,.35)+Z*abs(rnd(-.023,.46))**1.27
   ball(a,(r0*.88,r0*.97,r0*1.34),'splash',6,.09)
for t0 in [94,121,138,178,306,316,333,366,392,411,440,462,476,487,495,529,553,603,621]:
 for sign in [-1,1]:
  t=D(t0)+rnd(-3.83,4.21)
  p,f,s,u=pose(t)
  org=p+s*sign*rnd(2.38,2.83)
  rock(org-Z*.38,.477,.44,rnd(.63,.97),'basalt')
  for k in range(76):
   ang=rnd(-pi,pi);sz=rnd(.006,.029);reach=rnd(.066,.727)
   dx=V((cos(ang),sin(ang),0))*reach
   a=org+dx+Z*(.52-.57*reach+rnd(-.116,.226))
   ball(a,(sz*.8,sz,sz*1.37),'splash',6)
group('Landscape')
for k,t in enumerate(road(D(77),D(646),1.51)):
 if D(210)<t<D(296):continue
 p,f,s,u=pose(t,False)
 for j in [-1,1]:
  a=p+s*j*rnd(3.03,3.62)-Z*rnd(.28,.72)
  if k%5!=1:
   rock(a,rnd(.33,.61),rnd(.33,.71),rnd(.79,1.15),choice(['basalt','shale','moss']))
   if k%4==0:fern(a+Z*.81,rnd(.55,1.58))
  if k%4 in (2,3):
   a=p+s*j*rnd(3.82,4.21)+Z*.126
   ht=rnd(.869,1.65)
   rock(a,rnd(.59,.91),rnd(.571,1.22),ht,choice(['moss','shale']))
   fern(a+Z*ht*.77,rnd(.48,1.67))
  if k%7==0 and 110<at(t)<198:
   drape(p+s*j*3.32+Z*2.31,rnd(1.36,2.5),.64)
 if 438<at(t)<552 and k%6==0:panel(p+Z*3.21,p,2.13,1.6,186,'c3e4ff')
group('Channel')
for j in [-1,1]:
 rail(D(6),D(74),j*2.347,.114,.047,'gun',12)
 for i,t in enumerate(road(D(5),D(74),.49)):
  p,f,s,u=pose(t)
  for x in [.39,1.48,2.17]:bolt(p+s*j*x+u*.059,u,.031,'trim')
  if i%3:continue
  q1=p+s*j*2.58
  pipe(q1-f*.175+u*.246,q1+f*.175+u*.246,.147,'gun',16)
  cube(q1+u*.355,(.37,.159,.11),'steel',(s,f,u))
  bolt(q1+u*.426,u,.037)
 for i,t in enumerate(road(0,L,1.69)):
  p,f,s,u=pose(t)
  a=p+j*s*2.947+u*.27
  pipe(a-f*.08,a+f*.08,.166,'gun',16)
  bolt(a-s*j*.167,-s*j,.042,'bronze')
  if i%5==0:
   p0=a+u*.336+s*j*.227
   cube(p0,(.364,.361,.064),'weathered' if 'weathered' in mats else 'gun',(s,f,u))
   bolt(p0+u*.048,u,.047,'galvanized')
group('Landscape')
# Planked docks, horizontal belting on the channel edge, rope bridge joinery
for i in [163,518]:
 p,f,s,u=pose(D(i),False)
 for side in [-1,1]:
  for x in np.linspace(-6.25,6.25,29):
   pt=p+s*x+f*side*1.081+Z*(4.35+x*x*.025)
   bolt(pt+u*.074,u,.038,'bronze')
   beam(pt+Z*.066,pt+Z*1.148,.028,'mooring')
  for z0 in [4.18,4.064,4.97,5.51]:
   tube([p+f*side*.928+s*k+Z*(z0+k*k*.025)for k in np.linspace(-6.25,6.25,39)],.076 if z0<4.5 else .038,'timber' if z0<4.5 else 'mooring')
  for j in [-1,1]:
   b=p+s*j*5.67+f*side*.179+Z*5.23
   for k in range(6):ring(b+Z*k*.061,Z,.307,.036,'mooring',18)
   drape(b-Z*.45,1.33,.67)
for t1,t2 in [(95,130),(339,366),(525,548),(645,680)]:
 for j in [-1,1]:
  pts=[]
  for t in road(D(t1),D(t2),2.21):
   p=offset(t,j*3.12,.51)
   for k in range(6):ring(p+Z*(.83+.051*k),Z,.15,.031,'mooring',14)
   if pts:
    tube([pts[-1].lerp(p,a)+Z*(1.213-.31*sin(pi*a))for a in np.linspace(0,1,15)],.039,'mooring',10)
   pts.append(p)
   if j==1 and int(t)%4==0:
    a=p+Z*1.62
    pipe(a-Z*.237,a+Z*.108,.162,'warm',12)
    for k in [-1,1]:pipe(a-Z*.052+Z*.18*k,a-Z*.052+Z*.229*k,.21,'gun',14)
    for c,r in circle(6):
     o=V((c,r,0))*.161
     pipe(a+o-Z*.24,a+o+Z*.102,.017,'bronze',7)
    light(a-s*j*.21,126,'ffae52',.367)
for i,t in enumerate(road(D(661),D(687),2.5)):
 p,f,s,u=pose(t,False)
 for j in [-1,1]:
  a=p+s*j*4
  for n in range(9):
   a0=a+u*.837+f*(n-4)*.291
   cube(a0,(2.665,.284,.11),'ash',(s,f,u))
   for l in [-1,1]:bolt(a0+s*l*1.03+u*.056,u,.035)
  beam(a+Z*3.14,a-s*j*1.774+Z*4.96,.156,'timber')
  a0=a-Z*.04
  for k in range(6):ring(a0+Z*(.943+k*.058),Z,.154,.033,'mooring',16)
  for x in [-1,1]:beam(a+s*x*.831+Z*4.79-f*1.61,a+s*x*.831+Z*4.79+f*1.61,.14,'timber')
for group0 in ['Tunnel']:
 group(group0)
 for t in road(D(213),D(291),2.43):
  p,f,s,u=pose(t,False)
  for j in [-1,1]:
   x=p+j*s*rnd(3.18,3.67)
   rock(x-Z*.71,.78,.74,rnd(1.06,2.52),choice(['shale','basalt']))
   if at(t)<241:drape(x+Z*3.984,1.874,.33)
   if at(t)>248:light(x-s*j*.97+Z*.68,79,'ff661c',.534)
group(cars[0].name)
for r,h,w,m in [(1.822,.361,.042,'wrap'),(1.849,.278,.031,'harness'),(1.693,.421,.046,'gasket'),(1.618,.48,.021,'safety'),(1.473,.702,.025,'mooring'),(.827,.33,.028,'gun'),(.365,.358,.026,'webbing')]:
 ring((0,0,h),Z,r,w,m,112)
for j in range(96):
 a=tau*j/96;s=X*cos(a)+Y*sin(a);f=Z.cross(s)
 r=1.58
 if j%4==0:
  tube([s*(r+.291*cos(ang))+Z*(.204+.291*sin(ang)) for ang in np.linspace(-1.27,1.96,16)],.012,'gasket',8)
  rounded(s*1.653+Z*.487,(.177,.171,.055),'wrap',.029,(s,f,Z))
  bolt(s*1.681+Z*.517,Z,.027,'chrome')
 if j%12==0:
  tube([s*(r+.304*cos(ang))+Z*(.204+.304*sin(ang)) for ang in np.linspace(-1.27,2.17,19)],.041,'harness',8)
  for a0 in [-1,1]:bolt(s*1.884+Z*.261+f*a0*.066,s,.024,'trim')
 if j%2==0:
  pipe(s*.538+Z*.878-f*.024,s*.538+Z*.878+f*.024,.054,'wrap',14)
for i in range(8):
 a=tau*(i+.5)/8;s=X*cos(a)+Y*sin(a);f=Z.cross(s)
 rounded(s*1.111+Z*.672,(.456,.62,.119),'webbing',.084,(s,f,Z))
 rounded(s*1.278+Z*.927,(.206,.691,.557),'wax',.081,(s,f,Z))
 rounded(s*1.166+Z*.941,(.121,.529,.432),'leather',.061,(s,f,Z))
 for l in range(5):
  rounded(s*1.113+Z*(.824+l*.071),(.084,.488,.068),'pads',.033,(s,f,Z))
 for j in [-1,1]:
  a0=s*1.31+f*j*.345+Z*1.235
  grip(a0-j*f*.037,a0-j*f*.263,.059,'wrap',9)
  pipe(a0-Z*.614,a0-Z*.069,.061,'galvanized',14)
  for k in (.012,.129,.603):ring(a0-Z*k,Z,.065,.012,'brass',14)
  a1=s*.92+f*j*.314+Z*.649
  rounded(a1,(.19,.083,.121),'harness',.034,(s,f,Z))
  bolt(a1-s*.096,-s,.029,'chrome')
  b=s*1.13+Z*.743+f*j*.26
  beam(b,b-s*.217-f*j*.233,.067,'harness',.033)
  bolt(s*1.43+f*j*.27+Z*.909,s,.042,'bolts')
  beam(s*1.368+f*j*.297+Z*.755,s*1.488+f*j*.321+Z*.566,.048,'harness')
 rounded(s*.925+Z*.762,(.123,.136,.07),'gun',.024,(s,f,Z))
 rounded(s*.925+Z*.796,(.091,.069,.021),'buckle',.008,(s,f,Z))
 rounded(s*.476+Z*.866,(.223,.128,.131),'wrap',.037,(s,f,Z))
 bolt(s*.481+Z*.94,Z,.031,'chrome')
 for j in [-1,1]:bolt(s*.714+Z*.333+f*j*.079,Z,.037,'brass')
 pipe(s*.333+Z*.531,s*.481+Z*.83,.025,'gun',14)
pipe((0,0,.528),(0,0,.57),.344,'galvanized',48)
pipe((0,0,.578),(0,0,.596),.255,'gasket',48)
ring((0,0,.596),Z,.223,.014,'safety',32)
for c,r in circle(8):bolt((c*.298,r*.298,.574),Z,.021,'chrome')
