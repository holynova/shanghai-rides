exec(Path('src/coaster.py').read_text())
exec(Path('src/nature.py').read_text())
motion([(0,2.2),(12,2.7),(68,2.7),(83,4.1),(147,4.6),(180,5),(221,3.85),(252,3.6),(279,6.5),(296,7.9),(328,5.3),(364,4.8),(400,3.9),(440,5.3),(458,8),(480,7),(525,4.6),(615,4.8),(657,4),(690,2.2)],669)
plinth(163,166)
def animate_mat(m,speed):
 n=mats[m].node_tree.nodes.get('Noise Texture')
 if n:
  n.noise_dimensions='4D'
  for fr in [1,total*fps]:
   n.inputs['W'].default_value=fr/fps*speed;n.inputs['W'].keyframe_insert('default_value',frame=fr)
animate_mat('foam',.9);animate_mat('stream',.52);animate_mat('river',.7)
group('Channel')
for j in [-1,1]:
 profile(0,L,[(0,-.87),(j*3.69,-.87),(j*3.69,.61),(j*3.14,.61),(j*3.02,-.53),(0,-.53)],'stone')
 rail(0,L,j*2.97,.26,.12,'bark')
for t in road(0,L,6.5):
 p,f,s,u=pose(t)
 if safe(p,6.3,p.z-2.2):
  for j in [-1,1]:
   a=p+s*j*2.16-u*.82
   cube((a+top(a,0))*.5,(1.04,1.27,a.z),'pave',(V((s.x,s.y,0)).normalized(),V((f.x,f.y,0)).normalized(),Z))
for t in road(D(5),D(74),.49):
 p,f,s,u=pose(t)
 cube(p-u*.086,(5.94,.48,.21),'rubber',(s,f,u))
 cube(p+u*.025,(5.77,.049,.061),'alloy',(s,f,u))
 for j in [-1,1]:
  cube(p+j*s*2.6,(.38,.525,.37),'alloy',(s,f,u))
  if int(t/.49)%5==0:pipe(p+j*s*2.78,p+j*s*2.78+Z*1.57,.067,'timber')
for j in [-1,1]:
 for h in [.76,1.42]:rail(D(5),D(74),j*2.78,h,.069,'timber')
group('Water')
for a,b in [(0,5),(74,qmax)]:
 prev=None;verts=[];faces=[]
 for t in road(D(a),D(b),.145):
  p,f,s,u=pose(t)
  row=[]
  for j in range(-22,23):
   y=j*.147;z=.036*sin(3*t+y*1.4)+.028*cos(4*t-3*y)+.053*sin(1.6*t+.1*y)+.019*perlin(V((t*2.89,y*1.39,3.91)))+.018*sin(y*2.87+t*4.83)
   if D(290)<t<D(332) or D(455)<t<D(540):z*=1.52
   row.append(p+y*s+Z*z)
  ix=len(verts);verts.extend(row)
  if prev:
   for k in range(len(row)-1):
    h=(row[k]-p).z
    ii=ix+k
    faces.append((ii-45,ii-44,ii+1,ii))
  prev=row
 mesh(verts,faces,'river',True)
for i in range(0):
 t=rnd(D(75),L-2.85);side=rnd(-2.7,2.7)
 if abs(side)<.9 and not D(279)<t<D(338) and not D(448)<t<D(535):continue
 a=rnd(0,6.28)
 pts=[offset(t+j*.23,side+.2*sin(a+j*.72),.069+.066*sin(j*1.1+a)) for j in range(11)]
 strip(pts,[p+X*rnd(.02,.17)+Y*rnd(.02,.13)for p in pts],'foam' if i%2 else 'stream',True)
for i in range(0):
 t=rnd(D(75),L);p,f,s,u=pose(t)
 sign=choice([1,-1]);a=p+s*sign*rnd(1.15,2.97)
 b=a+f*rnd(.14,1.02)
 tube([a,a*.55+b*.45+Z*rnd(.079,.2),b],rnd(.009,.045),'foam',5)
 if i%5==0:
  for j in range(4):ball(a+Z*rnd(.03,.28)+f*rnd(-.29,.34),(.054,.056,rnd(.05,.14)),'foam',5,.2)
group('Landscape')
rim(124,128)
for i in range(240):
 a=rnd(0,tau);r=rnd(1,1.42)
 p=V((cos(a)*93*r,sin(a)*93*r,0))
 forest(p,rnd(6,18) if p.y>-54 else rnd(3,9),i%4==0)
for x,y,rx,ry,h in [(5,47,19,18,48),(18,33,12,13,37),(16,67,9,11,32),(-15,38,11,12,27),(-6,22,9,8,22),(-36,1,8,9,17),(-44,-6,6,9,12),(4,-61,7,5,7),(40,-43,14,10,11),(36,15,6,10,21),(31,34,6,14,23),(79,48,10,13,23),(81,18,8,14,23),(51,83,13,7,24)]:
 cliff(x,y,rx,ry,h)
for x,y,z,w,h in [(3,32,18,6,23),(3,26,1.8,9,18),(17,21,1,5,25),(-20,28,1,4,17),(-43,-14,.7,4,10)]:
 ball((x,y-3,z-.4),(w*1.49,w,.83),'stream',26)
 falls((x,y,z),w,h)
for i in range(740):
 p=V((rnd(-85,85),rnd(-80,78),.07));r=rnd(.8,3.3)
 if not safe(p,r+4.3):continue
 if i%4==0:forest(p,rnd(4,15),i%8==0)
 elif i%4==1:rock(p,r,r,r*rnd(.83,2.18),choice(['stone','mud','ochre','moss']))
 else:fern(p,r*1.3)
for t in road(0,L,2.48):
 p,f,s,u=pose(t)
 for j in [-1,1]:
  r=rnd(1.67,3.23)
  a=p+j*s*(3.03+r*.97)
  if not safe(a,r+2.84):continue
  if D(208)<t<D(307):h=p.z+rnd(5.52,12)
  elif t<D(74):h=p.z-rnd(.8,1.6)
  else:h=p.z+rnd(.19,3.7)
  h=max(h,.7);rock(top(a,0),r,r*1.24,h,choice(['stone','mud','basalt','shale','ochre']),11)
  fern(top(a,h*.92),rnd(1,2.87))
  if random.random()<.32:forest(top(a,h*.76),rnd(3,8),False)
  if random.random()<.58:rock(top(a-j*s*.88,h*.65),r*.62,r*.73,h*.33,'moss' if j>0 else 'stone')
for t1,t2 in [(95,130),(339,366),(525,548),(645,680)]:
 for j in [-1,1]:
  rail(D(t1),D(t2),j*3.12,1.67,.073,'bark')
  rail(D(t1),D(t2),j*3.12,1.39,.052,'plank')
  for t in road(D(t1),D(t2),2.21):
   a=offset(t,j*3.12,.51)
   pipe(a,a+Z*1.38,.145,'timber')
   ring(a+Z*1.16,Z,.147,.046,'sand',9)
for i in [163,518]:
 p,f,s,u=pose(D(i),False)
 for j in [-1,1]:
  a=p+j*s*5.66
  pipe(top(a,0),a+Z*6,.29,'bark')
  beam(a+Z*2.5,p+j*s*2+Z*4.32,.26,'bark')
 for k in np.linspace(-6.25,6.25,29):
  a=p+s*k+Z*(4.35+k*k*.025)
  cube(a,(.42,2.5,.15),'plank',(s,f,u))
  if abs(k%1.79)<.45:
   for j in [-1,1]:pipe(a+j*f*1.12,a+j*f*1.12+Z*1.27,.054,'bark')
 for j in [-1,1]:
  tube([p+j*f*1.12+s*k+Z*(5.55+k*k*.025)for k in np.linspace(-6.25,6.25,29)],.063,'timber')
# upstream debris
p,f,s,u=pose(D(197))
pipe(p-s*4.5+Z*1.88,p+s*5.7+Z*6.7,.61,'bark',14,.38)
for j in range(5):
 a=p+s*(j-2)+Z*(2.65+j*.57)
 pipe(a,a+f*rnd(-2,2)+Z*rnd(1,3),.158,'bark',8,.05)
# warm cavern
group('Tunnel')
tunnel(209,297,4.04,5.5,['basalt','shale','mud'])
for t in road(D(210),D(293),3.1):
 p,f,s,u=pose(t,False)
 if safe(p,6.01,99,p.z+4.5):rock(p+Z*4.86,5.3,5.22,rnd(3,11),choice(['basalt','stone','shale']))
 for j in [-1,1]:
  if at(t)>243:
   x=p+s*j*3.56
   tube([x+f*rnd(-.6,.5)+Z*.6,x+f+Z*.92,x+f*1.49+Z*1.69,x+2*f+Z*2.2],.064,'coral')
   for k in range(6):
    a=x+Z*rnd(.12,2.69)+f*rnd(-.5,2.22);ball(a,(.055,.052,.101),'warm',6)
  for l in range(4):
   a=p+s*rnd(0,2.7)*j+Z*5.07+f*rnd(-1,1)
   pipe(a,a-Z*rnd(.43,1.73),rnd(.134,.45),'basalt',7,.018)
 light(p+Z*2.48,268,'ff581a' if at(t)>243 else '4699f8',1.32)
group('Landscape')
cabin((-62,-72,.48),10,8)
for t in road(D(661),D(687),2.5):
 p,f,s,u=pose(t,False)
 for j in [-1,1]:
  cube(p+s*j*4+Z*.67,(2.6,2.97,.26),'timber',(s,f,u))
  pipe(p+s*j*4+Z*.51,p+s*j*4+Z*5,.136,'bark')
 cube(p+Z*5,(10.28,3,.24),'bark',(s,f,u))
 light(p+Z*4,125,'ffbd63',1)
group('Highlight')
for a,b,m in [(0,6,'ice'),(6,73,'warm'),(73,209,'ice'),(209,299,'coral'),(299,qmax,'ice')]:rail(D(a),D(b),0,.46,.41,m)
# circular raft
cars.append(pivot('Expedition raft'))
pipe((0,0,-.12),(0,0,.23),1.58,'rubber',48)
ring((0,0,.202),Z,1.58,.285,'rubber',112)
pipe((0,0,.22),(0,0,.32),1.36,'timber',44)
for h in [.32,.43,.56]:ring((0,0,h),Z,1.48,.081,'orange' if h<.5 else 'yellow',60)
for i in range(8):
 a=tau*(i+.5)/8;s=X*cos(a)+Y*sin(a);f=Z.cross(s)
 cube(s*1.13+Z*.48,(.54,.714,.235),'orange',(s,f,Z))
 cube(s*1.12+Z*.623,(.457,.649,.104),'yellow',(s,f,Z))
 cube(s*1.35+Z*.821,(.17,.733,.729),'orange',(s,f,Z))
 for j in [-1,1]:
  b=s*1.31+j*f*.345+Z*.534
  pipe(b,b+Z*.703,.053,'alloy')
  pipe(b+Z*.7,b+Z*.7-j*f*.34,.057,'black')
 cube(s*1.246+Z*.913,(.082,.59,.382),'black',(s,f,Z))
ring((0,0,.877),Z,.538,.053,'steel',76)
for c,b in circle(4):
 a=V((c,b,0))*.47;pipe(a+Z*.24,a+Z*.89,.039,'alloy')
pipe((0,0,.25),(0,0,.53),.33,'orange',20)
for j in range(0):
 a=rnd(0,tau);p=(X*cos(a)+Y*sin(a))*rnd(1.78,2.03)+Z*rnd(-.01,.136)
 ball(p,(.08,.065,rnd(.061,.136)),'foam',5,.26)
def bob(t):
 k=ease((at(t)-72)/13)*ease((660-at(t))/14)
 return k*(.48*sin(t*.109)+.29*sin(.049*t)),k*(.055*sin(.79*t)+.017*sin(1.67*t)),k*.09*sin(t*.71)
def cart(t,i=0):
 p,f,s,u=pose(t);a,b,c=bob(t)
 return p+Z*(c+.059),orient(f,u)@Q(Z,a)@Q(Y,b)
def position(t):
 if t<6:return D(63+t*9)
 if t<18:return D((t-6)*55)
 if t<23:return D(526+(t-18)*2.14)
 if t<end:return ride(t-start)
 return D(335+(t-end)*8)
def cine(t,d):
 p,f,s,u=pose(d)
 if t<6:return V((124-9*t,-153,128-4*t)),V((4,0,13)),31
 if t<18:
  a=(t-6)/12;return V((66-121*a,-177+120*a,240+53*a)),V((0,0,5)),30.4
 if t<23:return p+Z*(5.11-.42*(t-18))+f*3.25+s*1.18,p+Z*.54,32
 if t<end:
  a,b,c=bob(d)
  eye=p-f*.88+Z*(1.91+c)+s*(a*.83)
  return eye,eye+f*6.8-s*(a*4.85)-u*1.17,16.4,u+s*b
 return V((94-14*(t-end),-107,87+(t-end)*3)),V((1,25,16)),24
groundcover()
exec(Path('src/rapids_details.py').read_text(encoding='utf8'))
landmarks=[(D(39),'上行输送带'),(D(252),'山体暗洞'),(D(460),'回流急弯')]
