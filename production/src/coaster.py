def motion(keys,initial):
 global mt,md
 sp=np.interp(q,*zip(*keys))
 times=np.r_[0,(np.diff(ds)/sp[1:]).cumsum()]
 md=np.r_[ds,ds[1:]+L];mt=np.r_[times,times[1:]+times[-1]]
 mt-=np.interp(D(initial),ds,times);mt*=duration/times[-1]
def ride(t):
 return float(np.interp(t,mt,md)%L)
def build_track():
 if K==1:mat('arcEdge','2fa7fe',.25,.2,1.6)
 group('Track')
 if K==1:
  rail(0,L,0,-.49,.248,'alloy',18)
 else:
  for x in [-.47,.47]:rail(0,L,x,-.45,.127,'bark',8)
 for j in [-1,1]:
  x=j*(.67 if K==1 else .57)
  rail(0,L,x,0,.076 if K==1 else .069,'steel',16)
  if K==1:rail(0,L,j*.75,-.125,.028,'arcEdge')
 for t in road(0,L,1.12 if K==1 else .84)[:-1]:
  p,f,s,u=pose(t);m='alloy' if K==1 else 'timber'
  cube(p-u*.175,(1.68,.195,.18),m,(s,f,u))
  if K==1:
   for j in [-1,1]:
    beam(p-u*.46,p+s*j*.645-u*.135,.101,'steel')
   if t>D(866) or t<D(43) or D(675)<t<D(743):
    cube(p,(.465,.98,.18),'black',(s,f,u))
    cube(p+u*.116,(.13,.92,.07),'steel',(s,f,u))
  else:
   for j in [-1,1]:
    cube(p+s*j*.57-u*.087,(.21,.175,.077),'alloy',(s,f,u))
    pipe(p-u*.123+s*j*.756,p-u*.068+s*j*.756,.036,'gold',6)
   if D(12)<t<D(45) or D(346)<t<D(391):
    cube(p,(.246,.8,.145),'alloy',(s,f,u))
    for d in [-.3,-.1,.1,.3]:cube(p+f*d+u*.096,(.18,.07,.046),'steel',(s,f,u))
 for i,t in enumerate(road(0,L,7.5 if K==1 else 4.55)[:-1]):
  p,f,s,u=pose(t)
  if K==1:
   a=p-u*.73
   if not safe(a,2.88,a.z-2.3):continue
   b=top(a,.19)
   pipe(b,a,.32,'alloy',10,.285)
   pipe(b,b+Z*.6,.685,'pave',12)
   pipe(a-Z*.3,a+Z*.316,.398,'steel',16)
   if t<D(247):
    for j in [-1,1]:
     bot=top(a+(s*j+f*.5)*4.5,.28)
     if not safe(bot,3.2,a.z-1):continue
     pipe(bot,a-Z*.8,.22,'ivory');pipe(bot-Z*.2,bot+Z*.32,.51,'pave')
  else:
   side=V((s.x,s.y,0)).normalized();a=p-u*.64
   beam(a-s*1.17,a+s*1.17,.24,'bark')
   if not safe(a,2.97,a.z-2):continue
   for j in [-1,1]:
    b=a+j*s*.89;c=top(b+j*side*a.z*.09,.13)
    beam(b,c,.273,'bark')
    cube(c+Z*.22,(.66,.71,.55),'stone')
    beam(c,a-j*s*.79,.135,'timber')
    beam(b,b+Z*.29,.112,'alloy')
 group('Track')
 for i,t in enumerate(road(0,L,1.12 if K==1 else .84)[:-1]):
  p,f,s,u=pose(t);r=.67 if K==1 else .57
  for j in (-1,1):
   cube(p+j*s*r-u*.097,(.285,.212,.081),'gun',(s,f,u))
   bolt(p+j*s*(r-.114)-u*.056,u,.025,'chrome',False)
   bolt(p+j*s*(r+.119)-u*.056,u,.025,'galvanized',False)
   if K==1 and (t>D(866) or t<D(43) or D(675)<t<D(743)):
    cube(p+s*j*.201+u*.101,(.052,.964,.058),'bronze',(s,f,u))
    for a in range(6):cube(p+s*j*.179+u*.12+f*(a-2.5)*.152,(.091,.037,.038),'galvanized',(s,f,u))
   if K==2 and i%3==0:
    cube(p+j*s*.578-u*.259,(.221,.236,.046),'bronze',(s,f,u))
    bolt(p+j*s*.829-u*.166,j*s,.042,'gun')
  if K==1 and i%6==0:flange(p-u*.49,f,.253,'gun',6)
  if K==2 and (D(12)<t<D(45) or D(346)<t<D(391)):
   for j in [-1,1]:
    for a in range(4):
     cen=p+f*(a-1.5)*.2+u*.146+s*j*.083
     cube(cen,(.026,.177,.063),'gun',(s,f,u))
     pipe(cen-f*.087-s*.021,cen-f*.087+s*.021,.039,'bronze',12)
 group('Highlight')
 for j in [-1,1]:
  rail(0,L,j*.54,.116,.107,'ice',7,.57)
def driver(t,d):
 p,f,s,u=pose(d)
 eye=p+u*1.455+f*.188-s*.39 if K==1 else p+u*1.81+f*.56-s*.25
 ff=(point(d+(4.7 if K==1 else 3.1))-p).normalized()
 return eye,eye+ff*7-u*(1.03 if K==1 else 1.28),16.4 if K==1 else 16.75,u
