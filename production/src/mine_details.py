# Mine hoist landing, fasteners and transport bogies
mat('leatherTan','71401e',.52,.03,0,222,.34,.003)
mat('weathered','48382d',.48,.76,0,58,.64,.006)
mat('rope','a6875a',.57,0,0,78,.41,.005)
mat('ceramic','804324',.74,0,0,2.63,.47,.032)
group('Track')
for j in [-1,1]:
 for a,b in [(10,45),(346,390)]:
  rail(D(a),D(b),j*.179,.11,.044,'weathered',10)
  rail(D(a),D(b),j*1.38,.808,.054,'timber',12)
  rail(D(a),D(b),j*1.38,.513,.025,'rope',9)
  rail(D(a),D(b),j*1.19,-.341,.096,'timber')
  for i,t in enumerate(road(D(a),D(b),.325)):
   p,f,s,u=pose(t)
   cube(p+s*j*1.129-u*.223,(.659,.304,.086),'ash' if i%4 else 'timber',(s,f,u))
   if i%4==0:
    beam(p+s*j*1.38-u*.324,p+s*j*1.38+Z*.916,.097,'bark')
    bolt(p+s*j*1.339+u*.789,-s*j,.033,'weathered')
   bolt(p+s*j*1.10-u*.181,u,.022,'weathered',False)
 for i,t in enumerate(road(0,L,4.55)[:-1]):
  p,f,s,u=pose(t);a=p-u*.64
  side=V((s.x,s.y,0)).normalized();b=a+j*s*.89;c=top(b+j*side*a.z*.09,.13)
  if not safe(a,2.97,a.z-2):continue
  for r in [.067,.193,.812,.93]:
   w=b.lerp(c,r)
   cube(w,(.365,.354,.111),'weathered',(side,Z.cross(side),Z))
   bolt(w+j*side*.181,j*side,.043,'bronze',False)
  if a.z>3.4:
   a1=offset(t+4.55,j*.89,-.64);a2=offset(t+4.55,0,-.64)
   if safe(a2,2.97,a2.z-2):
    beam(b-Z*.37,a1-Z*.37,.18,'timber')
    if safe(b.lerp(a1,.5),2.61,max(a.z,a2.z)-3):
     beam(c+Z*.484,a1-Z*.49,.136,'bark')
group('Tunnel')
for a,b in [(3,42),(313,389)]:
 for dx,zz in [(1.95,2.82),(1.93,2.64),(-1.99,1.67)]:
  tube([offset(t,dx,0,False)+Z*(zz-.17*abs(sin((t-D(a))/4.57*pi)))for t in road(D(a),D(b),.19)],.029,'rope' if zz>2.81 else 'weathered')
 for i,t in enumerate(road(D(a),D(b),4.6)):
  p,f,s,u=pose(t,False)
  for j in [-1,1]:
   for ht in [-.275,.247,1.89,2.08,2.87,3.082]:
    a0=p+s*j*2.06+Z*ht
    cube(a0,(.31,.32,.091),'weathered',(s,f,u))
    bolt(a0-f*.168,-f,.042,'bronze')
   if i%2==0:
    a0=p+s*j*1.81+Z*2.19
    for cc,dd in circle(6):
     xy=V((cc*.14,dd*.14,0))
     pipe(a0+xy-Z*.21,a0+xy+Z*.21,.012,'weathered',7)
    for iz in [-1,1]:
     ring(a0+Z*.179*iz,Z,.158,.021,'bronze')
     pipe(a0+Z*.237*iz,a0+Z*.30*iz,.151,'weathered',16,.073)
    ring(a0+Z*.318,Y,.078,.015,'brass')
   if i%3==2:
    a0=p+s*j*2.2+Z*.211+f*.892
    for l in range(3):
     c0=a0+Z*l*.198
     beam(c0-f*.531,c0+f*.48,.183,'ash')
    drape(a0+Z*.8,.753,.38)
   for l in range(9):
    r=rnd(.09,.32)
    rock(p+s*j*rnd(1.34,2.13)+f*rnd(-2,2)-Z*.73,r,r*.97,.17+r,choice(['mud','basalt','ochre']))
  if i%3==1:panel(p+Z*2.95,p-f*1.5,1.3,.67,88,'fdb765')
group('Landscape')
for t in road(D(583),D(600),2.7):
 p,f,s,u=pose(t,False)
 for j in [-1,1]:
  for i in range(9):
   a=p+s*j*2.48+f*(i-4)*.31+u*.21
   cube(a,(2.15,.285,.093),'ash',(s,f,u))
   for x in [-.86,.86]:bolt(a+s*x+u*.052,u,.031,'weathered')
  for l in range(3):
   beam(p+s*j*2.741+f*1.414+Z*(1.32+.38*l),p+s*j*2.731-f*1.383+Z*(1.32+.38*l),.115,'timber')
  beam(p+s*j*2.75+Z*2.43,p+s*j*.889+Z*4.12,.186,'timber')
for x,y,z,w,d in [(-31,-26,.35,9,7),(0,34,.18,7,6),(-59,23,.3,6.6,6)]:
 p=V((x,y,z))
 for j in [-1,1]:
  a=p+Z*w*.68+X*j*w*.299
  ax=(X*.865-Z*.501*j).normalized();up=ax.cross(Y)
  for i in range(11):
   for k in range(15):
    a1=a+ax*w*(i-5)*.069+Y*d*(k-7)*.083+up*.25
    cube(a1,(w*.083,d*.081,.073),'ceramic' if rnd(0,1)<.84 else 'brick',(ax,Y,up))
  for i in [-1,1]:
   a1=p+Y*j*d*.5+X*i*w*.456
   for zt in [.46,w*.49]:
    cube(a1+Z*zt,(.318,.354,.18),'weathered')
   light(a1-Y*j*.195+Z*1.78,107,'ffa553',.495)
# Scalloped shorelines and runoff from the rock faces
for x0,y0,w0,h0 in [(-11,-9,5,13),(7,-33,4.8,7),(-28,-15,3,7),(35,-1,2,6)]:
 p=V((x0,y0-3,.559))
 aa=[p];ff=[]
 for k,(c0,s0) in enumerate(circle(85)):
  rr=(1+.041*cos(k*.61)+.047*sin(k*.3))
  a=p+V((c0*(w0*1.58+3.37)*rr,s0*(w0+3.04)*rr,0))
  aa.append(a);ff.append((0,k+1,(k+1)%85+1))
  rock(a-Z*.477,rnd(.41,.937),rnd(.456,1.31),rnd(.61,1.47),choice(['stone','mud','moss','ochre']))
  if k%3==0:fern(a+Z*.25,rnd(.629,1.342))
 mesh(aa,ff,'stream',True)
 for k in range(56):
  a=p+V((rnd(-w0*.53,w0*.53),rnd(.521,2.28),.037))
  ball(a,(rnd(.213,.445),rnd(.224,.537),rnd(.039,.153)),'spray',8,.15)
group('Landscape')
for t in [152,173,212,415,462,508]:
 p,f,s,u=pose(D(t),False)
 panel(p+Z*5.16+2*s,p,3,2.34,258,'ffddb3')
for car in cars:
 group(car.name)
 for j in [-1,1]:
  for k in [-1,1]:
   p=V((j*.759,k*.97,.408))
   for r,m in [(.273,'weathered'),(.216,'chrome'),(.125,'bronze')]:ring(p+X*j*.197,X,r,.017,m,32)
   for c0,d0 in circle(8):bolt(p+X*j*.199+(Y*c0+Z*d0)*.179,j*X,.022,'trim',False)
   bolt(p+X*j*.22,X*j,.056,'brass')
   for z0 in range(5):
    a=V(((.829+z0*.044)*j,k*.964,.531+.173*z0))
    bolt(a,X*j,.038,'bronze')
    a=V((.674*j,k*(1.23+z0*.039),.533+.176*z0))
    bolt(a,Y*k,.038,'bronze')
   for i in range(4):
    a=V((j*.656,i*.069-.051+.978*k,1.31))
    bolt(a,Z,.026,'brass',False)
   b=V((j*.895,k*1.227,1.328))
   rounded(b,(.181,.306,.128),'weathered',.041)
   bolt(b+Z*.073,Z,.031,'brass')
   bolt(b+X*j*.092,X*j,.038,'bronze')
   a=V((j*.377,k*.57,.925))
   rounded(a,(.699,.737,.173),'leatherTan',.078)
   rounded(a-Y*.303+Z*.262,(.663,.15,.582),'leather',.091)
   rounded(a-Y*.301+Z*.612,(.551,.169,.191),'leatherTan',.066)
   for i in range(5):
    rounded(a-Y*.249+Z*.284+X*(i-2)*.125,(.115,.151,.409),'leather',.051)
   a0=V((j*.58,.749*k,.198))
   pipe(a0-X*.083,a0+X*.082,.137,'tyre',24)
   pipe(a0+X*j*.068,a0+X*j*.11,.106,'steel',20)
   bolt(a0+X*j*.11,j*X,.036)
  cube((j*.947,0,1.315),(.082,2.66,.132),'weathered')
  for yi in [-.803,-.57,-.306,.306,.57,.803]:
   bolt((j*.984,yi,1.312),X*j,.026,'brass')
  for yi in [-1,1]:
   a=V((j*.633,1.03*yi,1.427))
   pipe(a-Z*.126,a+Z*.049,.057,'weathered',18)
   for z0 in [-.071,.045]:ring(a+Z*z0,Z,.055,.008,'brass',24)
  grip((j*.55,1.029,1.481),(j*.089,1.029,1.481),.055,'leatherTan',21)
  rounded((j*.632,1.029,1.482),(.161,.142,.133),'weathered',.067)
  bolt((j*.629,.954,1.488),-Y,.031,'brass')
  bolt((j*.629,1.029,1.549),Z,.032,'bronze')
  for x0 in [.105,.37,.537,.869]:
   bolt((j*x0,1.288,1.395),Z,.023,'weathered')
  for k in range(9):
   b=V((j*(.181+k*.082),1.219,1.311))
   pipe(b,b-Y*.009,.014,'bronze',10)
 rounded((0,1.031,1.48),(.144,.121,.116),'bronze',.037)
 bolt((0,.969,1.48),-Y,.036,'weathered')
