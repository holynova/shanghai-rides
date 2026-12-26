group('Landscape')
for i in range(473):
 x,y=rnd(-175,167),rnd(59,149)
 if i%2:x,y=choice([-1,1])*rnd(41,149),rnd(-42,54)
 forest((x,y,0),rnd(13,35)+4*sin(x*.104),i%4==1)
for j in [-1,1]:
 for i in range(-15,16):
  cube((i*2,j*13.51,.108),(1.982,.284,.276),'sand')
  for k in range(6):cube((i*2+.331*k-.84,j*13.17,.167),(.315,.45,.074),'brick')
 for y in [16.4,21.2]:
  cube((0,y*j,.026),(83,.177,.093),'sand')
 cube((0,18.85*j,.018),(83,4.56,.045),'pave')
 for i in range(-20,20):cube((i*2,y*j-2.31*j,.044),(.016,4.57,.009),'joint')
for j in [-1,1]:
 for i in range(5):
  p=V((j*32.2,-13+6*i,0))
  forest(p,rnd(5,10))
  pipe(p,p+Z*.36,1.48,'sand',36);pipe(p+Z*.37,p+Z*.39,1.35,'dirt',36)

for sign in (-1,1):
 # queue pen, marquee, lamp fittings and moulded accessory blocks
 for x in range(-25,26,2):
  y=sign*7.12
  for h in [.085,.6,1.06]:
   pipe((x,y,h+.18),(x+2,y,h+.18),.036,'galvanized',10)
  for k in range(8):
   p=V((x+k/4,y,.28));pipe(p,p+Z*.97,.018,'teal',7)
  p=V((x,y,.12));pipe(p,p+Z*1.15,.063,'teal');flange(p+Z*.07,Z,.104,'steel',4)
  if -11<x<11:
   for y1 in [sign*3.2,sign*5.8]:
    cube((x,y1,4.91),(1.36,.19,.11),'gun')
    cube((x,y1,4.836),(1.28,.157,.037),'lit')
   for k in range(6):
    cube((x+k/3-1,y*.619,5.23),(.037,4.21,.055),'ivory')
 for y in [7.8,10.36,11.72]:
  for x in range(-12,15,2):
   p=V((x,sign*y,.207));pipe(p,p+Z*1.01,.04,'galvanized');pipe(p+Z,p+Z+X*2,.033,'steel')
   pipe(p,p+Z*.14,.1,'alloy')
 for x in range(-10,11):
  p=V((x,sign*2.42,1.42))
  pipe(p,p+Z*1.16,.045,'gun')
  for t in range(5):pipe(p+X*(t/5)+Z*.06,p+X*(t/5)+Z*1.03,.021,'ivory')
  if x%2==0:
   rounded(p+Z*1.08,(.15,.17,.26),'gun',.04);ball(p+Z*1.22,(.055,.067,.073),'ochreLight',12)
 for y in [2.33,6.45]:
  cube((0,y*sign,5.063),(21.21,.17,.448),'blue')
  cube((0,y*sign+sign*.09,5.198),(21.26,.04,.096),'yellow')
  for x in range(-10,11):
   for j in [0,1]:cube((x+j*.5,y*sign+sign*.1,4.96),(.49,.032,.191),'black' if j else 'ivory')
 for x in range(-38,39,4):
  y=sign*(rnd(15.5,23.4) if sign>0 else rnd(22.1,32))
  if sign<0 and abs(x)<34:continue
  forest((x,y,0),rnd(7,13))
  if abs(x)<28 and x%8==0:
   p=V((x,y-2,.21));w=rnd(2.14,3.1);h=rnd(1.8,4.18);m=choice(['blue','yellow','red','green'])
   rounded(p+Z*h*.5,(w,w,h),m,.265)
   for a,b in itertools.product([-1,1],repeat=2):
    a=p+V((a*w*.238,b*w*.238,h));pipe(a-Z*.025,a+Z*.312,w*.15,m,32);ring(a+Z*.31,Z,w*.136,.037,m)
 for x in (-26,26):
  p=V((x,sign*6.7,.28))
  for k in range(3):ring(p+Z*(.45+k*.74),Z,1.08,.358,'red' if k!=1 else 'ivory')
for x in [-8,-5,-2,1,4,7]:
 for j in [-1,1]:
  a=V((x,j*3.58,3.85))
  panel(a,top(a,1.3),2.5,1,86,'ffddab')
for j in [-1,1]:
 for x in (-15,15):
  p=V((x,j*12.4,0))
  for n in range(3):
   a=p+Z*(8.96+n*.15)+X*(n-1)*.41
   pipe(a,a-Y*.32,.235,'gun',18);pipe(a-Y*.324,a-Y*.34,.201,'lit',18)
 # seamless asphalt joins and drains
 cube((j*19,0,.154),(.36,13,.03),'tread')
 for i in range(64):cube((j*19,-6.35+i*.2,.177),(.31,.044,.017),'gasket')
for i in range(-11,12):cube((i*2.5,0,.148),(.012,26.7,.042),'joint')
for y in range(-6,7):cube((0,y*2,.148),(60,.016,.042),'joint')
group('Track')
for j in [-1,1]:
 for h in [-1,1]:
  for t in [1.6,10,19.5,26,33]:
   a=offset(t if j<0 else L-t,h*1.27,-1.11)
   b=V((a.x+(1.6 if t<12 else .2)*j,(3.85 if t<20 else 1.6)*-h,.24))
   if t<20:a.y=-h*3.85
   direction=(a-b).normalized()
   for u in (.068,.486,.876):
    flange(b.lerp(a,u),direction,.414 if t<20 else .336,'indigo',10)
   pipe(b+Z*.59,b+Z*.68,.637,'gun',32)
   for c,s in circle(12):bolt(b+V((.554*c,.554*s,.676)),Z,.039,'galvanized')
 for x,z,r,m in [(1.572,-.086,.045,'gun'),(1.691,-.067,.021,'trim'),(.744,-.117,.032,'gun'),(.688,-.114,.025,'galvanized'),(1.944,.171,.027,'vermilion')]:
  rail(0,L,x*j,z,r,m,10,.174)
 for t in road(0,L,.74):
  p,f,s,u=pose(t)
  cube(p+s*j*.98-u*.133,(.56,.24,.111),'gun',(s,f,u))
  cube(p+s*j*.98-u*.126,(.45,.16,.15),'galvanized',(s,f,u))
  for x in [.786,1.175]:bolt(p+j*x*s-u*.056,u,.037)
  cube(p+s*j*1.592-u*.125,(.219,.053,.151),'galvanized',(s,f,u))
  if 32<t<50:
   for x in [-1,1]:
    cube(p+j*s*(.45+x*.153)+u*.12,(.031,.61,.051),'bronze',(s,f,u))
    for y in [-1,1]:bolt(p+j*s*.45+f*.211*y+u*.136,u,.023,'chrome')
 for t in road(0,L,2.95):
  p,f,s,u=pose(t)
  cube(p+s*j*1.488-u*.189,(.93,.027,.029),'vermilion',(s,f,u))
  cube(p+s*j*1.958+u*.092,(.048,.063,.63),'vermilion',(s,f,u))
  for z in [0,.28]:bolt(p+j*s*1.931+u*z,-s*j,.039)
  for x in [.68,1.51]:bolt(p+j*s*x-u*.186,u,.038)
 for t in road(0,L,6.3):
  for x in [1.25,1.83]:
   p,f,s,u=pose(t)
   cube(p+j*s*x-u*.182,(.05,.4,.04),'enamel',(s,f,u))
for t in road(0,L,2.95):
 p,f,s,u=pose(t)
 cube(p-u*.185,(1.34,.031,.035),'vermilion',(s,f,u))
 if t<30 or t>52:
  for j in [-1,1]:beam(p+j*s*.26-f*.14-u*.165,p-f*.34-u*.165,.034,'safety')
for j in [-1,1]:
 for n in range(10):
  t=.79+n*.107 if j>0 else L-.79-n*.107;p,f,s,u=pose(t)
  for side in [-1,1]:
   cube(p+side*s*.972+u*.39,(.43,.056,.15),'safety' if n%2 else 'black',(s,f,u))
group(cars[0].name)
for j in [-1,1]:
 for k in [-1,1]:
  cen=V((j*1.67,k*2.89,.91))
  for x in [-.202,0,.199]:ring(cen+X*x,X,.747,.021,'gasket',48)
  for c,a in circle(8):
   d=Y*c+Z*a
   bolt(cen+X*j*.325+d*.291,X*j,.052,'chrome')
   tube([cen+X*j*.251+d*.546,cen+X*j*.265+d*.65],.008,'gun',6)
  ring(cen+X*j*.354,X,.152,.031,'trim',32)
 for k in range(5):
  y=2.46-k*1.22
  bolt((j*1.711,y,.829),X*j,.05,'chrome')
  for x in [.376,1.121]:
   p=V((x*j,y,1.16))
   rounded(p,(.63,.66,.17),'leather',.092)
   rounded(p-Y*.32+Z*.74,(.44,.19,.425),'pads',.096)
   rounded(p-Y*.255+Z*.803,(.36,.113,.173),'leather',.076)
   for sign in [-1,1]:
    b=p+X*sign*.221
    pipe(b+Z*.153+Y*.259,b+Z*.392+Y*.259,.047,'gun',14)
    grip(b+Z*.188+Y*.26,b+Z*.359+Y*.26,.055,'bar',6)
    pipe(b-Y*.287+Z*.661,b-Y*.287+Z*.704,.097,'gun',18)
    bolt(b+Z*.73-Y*.27,Z,.035)
    rounded(b+Y*.16+Z*.024,(.091,.163,.055),'red',.03)
    tube([b+Y*.126,b+Y*.23-Z*.05,b+Y*.25-Z*.19],.019,'gasket')
  pipe((j*1.61,y+.24,1.034),(j*1.61,y-.415,1.034),.041,'trim',12)
 # bonnet ventilation, inset control grips
 grip((j*.723,3.46,1.371),(j*.343,3.46,1.371),.057,'tyre',18)
 pipe((j*.691,3.461,1.206),(j*.691,3.461,1.355),.052,'chrome',20)
 for k in range(6):cube((j*(.827+.059*k),3.486,1.039-k*.019),(.029,.275,.038),'carbon')
 for x in [.217,.766]:bolt((j*x,3.556,1.196),Z,.034)
 rounded((j*1.444,-3.389,2.257),(.16,.825,.58),'blue',.094)
rounded((0,3.455,1.215),(.68,.358,.21),'carbon',.106)
rounded((0,3.337,1.257),(.537,.167,.139),'gun',.048)
for i in range(11):
 c='red' if i>8 else 'orange' if i>6 else 'ochreLight' if i>4 else 'yellow'
 cube((-.192+i*.0384,3.247,1.276),(.022,.024,.039),c)
for j in [-1,1]:
 for r in [.046,.061]:ring((j*.267,3.282,1.267),Y,r,.006,'galvanized')
 for z in [1.203,1.292]:bolt((j*.258,3.264,z),-Y,.011)
