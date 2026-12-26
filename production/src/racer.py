plinth(64,32)
mat('indigo','554089',.38,.34);mat('pumpkin','ff7015',.32,.13);mat('vermilion','dc3712',.35,.2)
group('Landscape')
cube((0,0,.07),(61,27,.12),'pave')
for y in [-9,9]:
 cube((0,y,.16),(53,3.5,.12),'sand')
 for x in range(-24,25,3):cube((x,y,.23),(1.15,2,.04),'brick')
for i in range(205):
 a=rnd(0,tau);d=rnd(1,2.65);x,y=cos(a)*35*d,sin(a)*18*d
 if y<0 and abs(x)<43:continue
 forest((x,y,0),rnd(5,16),i%4==0)
for j in [-1,1]:
 for i in range(0):
  x=rnd(-38,38);y=rnd(14,20)*j
  w=rnd(2.5,5.2);h=rnd(2,7) if j>0 else rnd(.5,1.5);c=choice(['red','teal','green','blue','yellow'])
  cube((x,y,h/2),(w,w,h),c)
  for k in [-1,1]:
   for l in [-1,1]:
    p=V((x+w*k*.25,y+w*l*.25,h));pipe(p,p+Z*.46,w*.143,c,12)
 for x in [-28,-15,0,15,28]:
  p=V((x,j*12.4,0));pipe(p,p+Z*9.6,.13,'teal')
  ball(p+Z*9.45,.39,'yellow')
  if j<0:continue
  if x<28:
   for a in np.arange(0,1,.05):
    n=min(15,28-x) if x!=-28 else 13
    b=p+V((a*n,0,9.25-sin(a*pi)*1.7));e=p+V(((a+.05)*n,0,9.25-sin((a+.05)*pi)*1.7))
    pipe(b,e,.025,'black',5)
    if int(round(a*20))%2==0:
     ball(b-Z*.19,(.14,.14,.25),choice(['red','blue','yellow','lit','orange']),8)
for x in range(-9,10,3):
 for j in [-1,1]:
  y=4.4*j
  pipe((x,y,.12),(x,y,5.25),.156,'teal')
  cube((x,y,5.1),(3.05,4.1,.22),'blue' if x%2 else 'ivory')
  for k in [-1,1]:beam((x,y,4.15),(x,y+k*1.7,4.96),.105,'yellow')
  cube((x,j*4.2,1.2),(3,3.5,.45),'teal')
  for k in [-1,0,1]:
   cube((x+k,j*2.58,1.97),(.065,.067,1.13),'yellow')
   cube((x+k,j*2.58,2.52),(1,.07,.07),'yellow')
for j in [-1,1]:
 for i in range(-8,9):
  for l in [0,1]:cube((i*.68,j*2.91+.34*j*l,1.44),(.68,.34,.035),'ivory' if (i+l)%2 else 'black')
group('Track')
for j in (-1,1):
 profile(0,L,[(j*2.17,.46),(j*2.17,-.13),(j*1.98,-.41),(0,-.41),(0,-.2),(j*1.91,-.2),(j*1.98,.45),(j*2.17,.46)],'pumpkin')
 rail(0,L,j*2.1,.44,.12,'orange',12)
 rail(0,L,j*2.17,.18,.058,'yellow',10)
 rail(0,L,j*.98,.04,.106,'steel',14)
 rail(0,L,j*1.68,-.17,.08,'vermilion')
 rail(0,L,j*.81,-.52,.17,'indigo')
 for t in road(0,L,.74):
  p,f,s,u=pose(t)
  cube(p-u*.147+j*s*.98,(.33,.19,.215),'alloy',(s,f,u))
  cube(p-u*.49+j*s*1.28,(1.79,.135,.18),'vermilion',(s,f,u))
  if t<1.5 or t>L-1.5:
   cube(p+j*s*.98+u*.1,(.48,.28,.4),'rubber',(s,f,u))
  if 32<t<50:
   cube(p+j*s*.45,(.33,.66,.21),'alloy',(s,f,u))
   cube(p+j*s*.45+.118*u,(.23,.55,.04),'steel',(s,f,u))
for t in road(0,L,2.5):
 p,f,s,u=pose(t)
 cube(p-u*.68,(3.3,.37,.34),'indigo',(s,f,u))
for j in [-1,1]:
 for h in [-1,1]:
  for t in [1.6,10,19.5,26,33]:
   a=offset(t if j<0 else L-t,h*1.27,-1.11)
   b=V((a.x+(1.6 if t<12 else .2)*j,(3.85 if t<20 else 1.6)*-h,.24))
   if t<20:
    pipe(a,V((a.x,-h*3.85,a.z)),.365,'indigo',16)
    a.y=-h*3.85
   pipe(b,a,.41 if t<20 else .33,'indigo',18)
   pipe(b-Z*.2,b+Z*.45,.79,'pave',16)
   pipe(b+Z*.43,b+Z*.61,.59,'alloy',14)
   if t<19:
    b=V((j*14,-h*4.22,.32));a2=V((a.x,-h*3.56,a.z))
    pipe(a,a2,.31,'indigo',12);pipe(a2,b,.32,'indigo',14)
    cube(b,(1.42,1.42,.57),'pave')
    pipe(a,a+Z*.45,.54,'indigo',12)
  a=offset(1.6 if j<0 else L-1.6,h*1.27,-1.11);a.y=-h*3.85
  for z in [4,10,17,23]:
   b=V((j*14,-h*4.22,.32)).lerp(V((a.x,-h*3.56,a.z)),(z-.32)/(a.z-.32))
   c=V((a.x+j*1.6,-h*3.85,.24)).lerp(a,(z-.24)/(a.z-.24))
   pipe(b,c,.18,'indigo',16)
   for t in [.12,.84]:flange(b.lerp(c,t),(c-b).normalized(),.18,'indigo',6)
group('Highlight')
for j in [-1,1]:rail(32,50,j*.45,.24,.14,'ice',10)
cars.append(pivot('Racer • 20 seats'))
cube((0,0,.58),(3.41,7.05,.72),'green')
cube((0,0,.42),(2.7,6.73,.46),'black')
for h in [-1,1]:
 for j in [-1,1]:
  x=1.67*j;y=h*2.89
  pipe((x-.25,y,.91),(x+.25,y,.91),.764,'rubber',28)
  pipe((x,y,.91),(x+j*.32,y,.91),.49,'blue',28)
  pipe((x,y,.91),(x+j*.355,y,.91),.23,'yellow',20)
  ring((x+j*.32,y,.91),X,.414,.041,'ice')
  for c,s in circle(16):
   ax=Y*c+Z*s;cube(V((x,y,.91))+.748*ax,(.47,.114,.057),'black',(X,ax.cross(X),ax))
 cube((h*1.52,0,.98),(.17,4.61,.45),'blue')
 beam((h*1.5,-2.4,.96),(h*1.5,-3.39,2.21),.141,'blue')
cube((0,-3.39,2.2),(3.72,.67,.19),'blue')
ball((0,3.44,.77),(1.42,.79,.45),'green',22)
cube((0,3.56,1.14),(1.69,.32,.11),'blue')
for j in [-1,1]:
 pipe((j*.69,3.46,1.15),(j*.69,3.46,1.38),.043,'alloy')
 pipe((j*.69,3.46,1.37),(j*.36,3.46,1.37),.054,'rubber')
for i in range(5):
 for x in [-1.125,-.375,.375,1.125]:
  y=2.4-1.22*i
  cube((x,y,1.02),(.705,.8,.19),'blue')
  ball((x,y-.34,1.54),(.352,.175,.662),'blue',14)
  ball((x,y-.243,1.53),(.282,.109,.531),'black',12)
  for j in [-1,1]:
   tube([(x+j*.207,y-.23,1.91),(x+j*.241,y+.074,1.924),(x+j*.236,y+.28,1.67),(x+j*.22,y+.34,1.33)],.067,'yellow')
  pipe((x-.26,y+.35,1.34),(x+.26,y+.35,1.34),.07,'yellow')
def race(t):
 period=7.2
 return 41-35.45*sin(t*tau/period)*ease((t+1.8)/9)*ease((duration-t)/6)
def ride(t):
 return race(t)
def position(sec):
 if sec<6:return 41+32*sin((sec-1)*.82)
 if sec<18:return 41+35*sin((sec-6)*.86)
 if sec<23:return 41+27+4*sin((sec-18)*.95)
 if sec<end:return ride(sec-start)
 return 41+34*sin((sec-end)*.85)
def cine(t,d):
 p,f,s,u=pose(d)
 if t<6:return V((37-t*3.6,-68+1.3*t,33-t*1.75)),V((0,0,12)),31
 if t<18:
  a=(t-6)/12;return V((-27+48*a,-72+9*sin(pi*a),46-18*a)),V((0,0,13)),30
 if t<23:return p+s*(6.8-(t-18)*.48)+f*(8.1-.50*(t-18))+u*6.9,p+u,31
 if t<end:
  eye=p+u*2.02+s*.37+f*2.48
  return eye,eye+f*6-u*.87,16.5,u
 return V((33-(t-end)*2.87,-60,20+(t-end)*3)),V((4,0,14)),28
landmarks=[(41,'谷底推进区'),(5,'垂直段'),(73,'弧形钢轨')]

group('Landscape')
for i in range(250):
 x=rnd(-154,134);y=rnd(41,95)
 forest((x,y,.1),rnd(9,29),i%4!=0)
for i in range(0):
 a=rnd(0,tau)
 if sin(a)<-.22:continue
 p=V((cos(a)*rnd(35,49),sin(a)*rnd(22,36),0))
 pipe(p,p+Z*rnd(6,19),.28,'lime',9,.06)
exec(Path('src/racer_details.py').read_text(encoding='utf8'))
