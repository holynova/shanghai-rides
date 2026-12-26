mat('basalt','645953',.87,0,0,1.42,.61,.18)
mat('ochre','957452',.92,0,0,1.3,.53,.16)
mat('feldspar','c49f79',.84,0,0,1.1,.45,.11)
mat('limestone','aca398',.78,0,0,.93,.55,.18)
mat('mud','75513c',.92,0,0,2.33,.42,.13)
mat('moss','647135',.84,0,0,2.01,.65,.09)
mat('shale','57463f',.78,0,0,.87,.5,.21)
mat('foam','d7f4ed',.29,.22,.27,3.3,.38,.043)
mat('stream','3eacb2',.17,.41,.12,1.7,.54,.09)
mat('river','277584',.17,.35,.08,1.4,.54,.074)
mat('vine','528033',.79,0,0,3,.36)
mat('sunleaf','9ab348',.6,0,0,2,.43)
def rock(p,w,d,h,m='stone',n=11):
 p=V(p);pts=[];faces=[]
 angles=[i*tau/n+rnd(-.11,.11) for i in range(n)]
 widths=[rnd(.73,1.065) for _ in range(n)]
 for i,(z,fac) in enumerate([(0,.78),(.21,1),(.68,.92),(.91,.78),(1,.47)]):
  for j,(a,wr) in enumerate(zip(angles,widths)):
   r=wr*fac*rnd(.89,1.1)
   pts.append(p+V((w*r*cos(a)+z*.09*w,d*r*sin(a),h*(z+rnd(-.042,.043)))))
   if i:
    a=(i-1)*n+j;b=(i-1)*n+(j+1)%n
    faces.extend([(a,b,b+n),(a,b+n,a+n)])
 faces.extend([tuple(range(n-1,-1,-1)),tuple(range(n*4,n*5))])
 mesh(pts,faces,m)
def fern(p,h):
 p=V(p)
 for i in range(10):
  a=i*2.4;u=V((cos(a),sin(a),0));s=Z.cross(u)
  r=h*rnd(.38,.86);z=h*rnd(.47,.98)
  a=p+u*r*.46+z*Z*.71
  b=p+u*r+z*Z*.84
  c=b+u*r*.23-Z*z*.19
  m=choice(['vine','leaf','sunleaf','jade'])
  mesh([p,a,a+s*h*.106,a-s*h*.106,b,b+s*h*.064,b-s*h*.064,c],[(0,1,2),(0,3,1),(1,4,5,2),(3,6,4,1),(4,7,5),(4,6,7)],m)
def falls(p,w,h,axis=X,normal=-Y):
 p=V(p)
 for i in range(int(w*8)):
  y=rnd(-w*.5,w*.5);o=rnd(0,.44);seg=26
  pts=[p+y*axis+Z*h*(1-t*t)+normal*(o+t*h*.142)+axis*rnd(-.041,.041) for t in np.linspace(0,1,seg)]
  strip(pts,[q+rnd(.07,.29)*axis for q in pts],choice(['foam','foam','stream','ivory']),True)
  for j in range(2):
   ball(pts[-1]+normal*rnd(-.19,.54),(.33,.41,rnd(.15,.52)),'foam',6,.23)
def cliff(x,y,rx,ry,h,foot=0,green=True):
 # Built in strata; plant shelves are linked to each tower.
 p=V((x,y,foot))
 for j in range(5):
  f=1-.115*j;r=rx*f;t=ry*f
  a=p+Z*(j*h*.173)+X*rnd(-.1,.1)*r+Y*rnd(-.1,.1)*t
  rock(a,r,t,h*rnd(.31,.43),choice(['ochre','feldspar','stone','basalt','shale'] if K==2 else ['basalt','stone','limestone','shale']),12)
  for k in range(3):
   v=rnd(0,tau)
   b=a+V((cos(v)*r*.76,sin(v)*t*.76,0))
   rock(b,.28*r,.31*t,h*.31,choice(['stone','ochre','basalt','shale']))
   if green and k==1:fern(b+Z*h*.285,rnd(1.2,2.1))
 if green:
  for j in range(5):
   pt=p+V((rnd(-.26,.26)*rx,rnd(-.26,.26)*ry,h*.94))
   ball(pt,(rx*.24,ry*.27,.46),'moss',8,.26)
  forest(p+Z*h*.94,min(6.8,h*.47),True)
def tunnel(a,b,r,h,material):
 ts=road(D(a),D(b),1.05)
 rows=[]
 for t in ts:
  p,f,s,u=pose(t,False)
  row=[]
  for j in range(19):
   theta=-.33+(pi+.66)*j/18
   scale=rnd(.98,1.13)
   row.append(p+s*r*cos(theta)*scale+Z*h*sin(theta)*scale)
  rows.append(row)
 for i,(row,nxt) in enumerate(zip(rows,rows[1:])):
  strip(row,nxt,choice(material))
  strip([row[0],row[-1]],[nxt[0],nxt[-1]],'shale')
 for idx in [0,-1]:
  p,f,s,u=pose(ts[idx],False)
  for j in range(14):
   theta=j*pi/13;pos=p+s*(r+.8)*cos(theta)+Z*(h+.72)*sin(theta)
   ball(pos,(1.05,1.09,1.37),choice(['basalt','ochre','stone','shale']),9,.17,False)
def cabin(p,w,depth,m='plank'):
 p=V(p);h=w*.52
 cube(p+Z*h*.5,(w,depth,h),m)
 for i in range(9):
  for j in [-1,1]:
   cube(p+Y*(depth*.505*j)+Z*(i+.4)*h/9,(w*1.036,.095,.045),'bark')
 for j in [-1,1]:
  a=p+Z*(h+w*.16)+X*j*w*.299
  ax=(X*.865-Z*.501*j).normalized()
  cube(a,(w*.75,depth*1.22,.32),'brick',(ax,Y,ax.cross(Y)))
  for k in range(13):beam(a+Y*depth*(k/12-.5)*1.2-ax*(w*.375)+Z*.16,a+Y*depth*(k/12-.5)*1.2+ax*(w*.375)+Z*.16,.089,'bark')
  for l in [-1,1]:
   b=p+X*j*w*.46+Y*l*depth*.5
   beam(b,b+Z*h,.28,'bark')
   b=p+X*j*w*.239+Y*l*(depth*.5+.07)+Z*h*.53
   cube(b,(1.13,.075,1.29),'warm')
   for k in [-1,0,1]:
    cube(b+X*k*.53,(.082,.21,1.38),'bark');cube(b+Z*k*.61,(1.16,.21,.085),'bark')
 cube(p+V((.177*w,.27*depth,1.34*h)),(.85,.87,h*.91),'stone')

def rim(width,depth):
 group('Landscape')
 for i in range(54):
  a=i*tau/54;r=rnd(1.32,1.96)
  p=V((cos(a)*width*r,sin(a)*depth*r,-7))
  ball(p,(rnd(23,41),rnd(23,36),rnd(12,27)),'grass' if i%2 else 'moss',16,.067)
  for j in range(11):
   x=p+V((rnd(-21,21),rnd(-18,18),6))
   forest(x,rnd(8,29),True)
exec(Path('src/geology.py').read_text(encoding='utf8'))
