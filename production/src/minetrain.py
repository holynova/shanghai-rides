exec(Path('src/coaster.py').read_text())
exec(Path('src/nature.py').read_text())
motion([(0,4),(8,4),(46,4.8),(58,7),(81,12.9),(99,8),(121,12),(163,6),(190,11.4),(209,9.5),(253,10),(284,12),(308,6),(320,4),(351,3.8),(388,4),(404,7),(423,12.6),(442,7.8),(465,12.9),(497,9.4),(521,11),(549,10),(573,6),(588,4),(602,4)],598)
banks*=np.interp(q,[0,12,35,69,310,322,383,405,565,580,602],[0,0,.08,1,1,.14,.08,1,1,0,0]);plinth(148,102);build_track()
group('Landscape')
for j in range(180):
 a=rnd(0,tau);r=rnd(1,1.87)
 p=V((cos(a)*76*r,sin(a)*54*r,0))
 forest(p,rnd(6,16) if p.y>-34 else rnd(3,8),j%3!=0)
for x,y,rx,ry,h in [(-12,2,11,8,19),(1,-6,9,12,16),(-29,-4,9,12,12),(7,-23,8,8,11),(-21,-20,8,11,8),(-38,-14,4,6,7),(29,-25,4,4,9),(31,-17,3,3,6),(34,5,4,6,10),(-18,32,5,5,8),(15,31,7,6,12),(48,39,6,7,11),(-1,27,6,3,8)]:
 cliff(x,y,rx,ry,h)
for i in range(660):
 p=V((rnd(-69,69),rnd(-46,44),.06));r=rnd(.65,3.34)
 if not safe(p,r+2.93):continue
 if i%4==0:
  forest(p,rnd(4,9),i%8==0)
 elif i%4==1:rock(p,r,r,r*rnd(.83,2.18),choice(['stone','mud','ochre','moss']))
 else:fern(p,r)
for a,b in [(58,305),(401,574)]:
 for t in road(D(a),D(b),2):
  for j in [-1,1]:
   p=offset(t,j*rnd(3.7,5.5),0,False)
   if not safe(p,3.06):continue
   h=rnd(1.63,max(p.z+.7,2))
   r=rnd(.64,1.59)
   rock(top(p,0),r,r,h,choice(['moss','stone','ochre','shale']))
   fern(top(p,h*.9),rnd(.87,2.36))
for x,y,w,h in [(-11,-9,5,13),(7,-33,4.8,7),(-28,-15,3,7),(35,-1,2,6)]:
 ball((x,y-2,.22),(w*1.59,5.81,.45),'stream',52)
 falls((x,y,.75),w,h)
cabin((-31,-26,.35),9,7)
cabin((0,34,.18),7,6)
cabin((-59,23,.3),6.6,6)
for t in road(D(583),D(600),2.7):
 p,f,s,u=pose(t,False)
 for j in [-1,1]:
  cube(p+s*j*2.48,(2.14,2.85,.39),'plank',(s,f,u))
  beam(top(p+s*j*2.75,0),p+s*j*2.75+Z*4.2,.27,'bark')
  cube(p+u*4.31+s*j*1.9,(4.31,2.82,.22),'brick',((s-j*Z*.33).normalized(),f,(Z+j*s*.33).normalized()))
 light(p+Z*2.6,110,'ffb348',.7)
group('Tunnel')
for m,c in [('ruby','ff3875'),('amethyst','a44afb'),('amber','ff9714'),('diamond','45e3ff'),('emerald','23e494')]:mat(m,c,.128,.323,.735)
for a,b in [(3,42),(313,389)]:
 tunnel(a,b,2.67,3.91,['shale','mud','basalt'])
 for i,t in enumerate(road(D(a),D(b),4.6)):
  p,f,s,u=pose(t,False)
  for j in [-1,1]:
   beam(p+j*s*2.06-Z,p+j*s*2.06+Z*3.06,.23,'bark')
   beam(p+j*s*2.1+Z*2.01,p+j*s*1.25+Z*3.1,.2,'timber')
   if i%2==0:
    b1=p+s*j*1.81+Z*2.19
    pipe(b1-Z*.21,b1+Z*.22,.127,'warm')
    for k in [-1,1]:pipe(b1+Z*k*.165,b1+Z*k*.25,.153,'black')
    pipe(b1+Z*.17,b1+Z*.87,.017,'alloy')
    light(b1-s*j*.2,84,'ffa547',.4)
   if a>300 or i%4==0:
    c=choice(['ruby','amethyst','amber','diamond','emerald'])
    base=p+s*j*2.24+f*1.98
    for k in range(11):
     b2=base+f*rnd(-.92,.92)+Z*rnd(-.38,.86)+s*j*rnd(-.2,.29)
     tip=b2+Z*rnd(.2,1.25)-s*j*rnd(.05,.57)+f*rnd(-.31,.31)
     r0=rnd(.079,.254)
     tip1=b2.lerp(tip,.748);a0=(tip-b2).normalized();n1,n2=basis(a0)
     verts=[b2+(n1*u0+n2*v0)*r0 for u0,v0 in circle(6)]+[tip1+(n1*u0+n2*v0)*r0*.848 for u0,v0 in circle(6)]+[tip]
     mesh(verts,sides(6,False)+[(l+6,(l+1)%6+6,12)for l in range(6)],c)
    light(base+Z*1.5-s*j*.4,92,{'ruby':'f42865','amethyst':'af39fb','amber':'ffa733','diamond':'38c7ff','emerald':'26ecad'}[c],.55)
    rock(base-Z*1.2,.69,.96,1.36,'shale')
  beam(p-2.31*s+Z*3.06,p+2.31*s+Z*3.06,.27,'timber')
  if i%2==1:light(p+Z*2.65,188,'ffb064',.9)
 for t in road(D(a),D(b),3.55):
  p=point(t)
  if safe(p,4.8,99,p.z+3.6):
   q0=p+Z*3.7
   rock(q0,3.39,3.35,rnd(1.61,3.79),choice(['stone','ochre','moss']))
   if rnd(0,1)>.5:fern(q0+Z*2.05,1.36)
group('Highlight')
for a,b in [(9,49),(343,390)]:
 for j in [-1,1]:rail(D(a),D(b),j*.54,.167,.187,'warm')
for i in range(5):
 cars.append(pivot('Ore wagon %02d'%(i+1)))
 cube((0,0,.42),(1.55,2.7,.3),'alloy')
 for k in range(5):
  w=.704+k*.046;dep=1.12+k*.041
  for j in [-1,1]:
   y=.574*j
   if not k:cube((0,y,.73),(1.43,.93,.31),'bark')
   if not k:cube((0,y-.39,1.154),(1.51,.19,.69),'bark')
   cube((w*j,0,.53+k*.176),(.12,dep*2,.169),'plank' if k%2==0 else 'timber')
   cube((0,j*dep,.53+k*.176),(2*w+.1,.12,.169),'plank' if k%2==0 else 'timber')
   for x in [-.675,.675]:
    pipe((x,dep*j,.57+k*.176),(x,(dep+.113)*j,.57+k*.176),.035,'gold',8)
 for j in [-1,1]:
  for y in [-.97,.97]:
   p=V((.759*j,y,.408))
   pipe(p,p+X*j*.181,.32,'black',20)
   pipe(p,p+X*j*.193,.235,'alloy',16)
   pipe(p,p+X*j*.22,.125,'gold',10)
   beam((j*.761,y,.477),(j*.983,y,1.334),.131,'alloy')
  for x in [-.675,.675]:
   beam((x,j*1.18,.44),(x,j*1.35,1.324),.092,'alloy')
  cube((0,j*1.29,1.349),(1.96,.175,.09),'bark')
  pipe((j*.63,1.03,1.28),(j*.63,1.03,1.48),.045,'alloy')
 pipe((-.63,1.03,1.48),(.63,1.03,1.48),.047,'black',12)
def swing(d):return .082*sin(.338*d)+.09*float(np.interp(d,ds,banks))
def cart(t,i=0):
 p,f,s,u=pose(t)
 return p,orient(f,u)@Q(Y,swing(t))
def position(t):
 if t<6:return D(48+14*t)
 if t<18:return D((t-6)*48)
 if t<23:return D(144+(t-18)*3.64)
 if t<end:return ride(t-start)
 return D(382+14*(t-end))
def cine(t,d):
 p,f,s,u=pose(d)
 if t<6:return V((82-7*t,-119+2*t,76-3.2*t)),V((1,0,7)),32
 if t<18:
  a=(t-6)/12;return V((48-83*a,-121+39*a,122+41*a)),V((0,0,6)),33
 if t<23:return p+f*5.78-s*4.35+Z*(3.25-(t-18)*.285),p-f*1.64+Z,36
 if t<end:
  eye,focus,lens,u=driver(t,d)
  return eye+s*swing(d)*1.56,focus,lens,(u+s*swing(d)).normalized()
 return V((-112+(t-end)*4,112,53)),V((-16,6,7)),32
landmarks=[(D(28),'第一次提升'),(D(366),'矿洞内提升'),(D(467),'栈桥下穿')]

rim(99,97)
groundcover()
exec(Path('src/mine_details.py').read_text(encoding='utf8'))
