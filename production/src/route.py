"""Construct smooth three-dimensional centre lines. q is a map station, not design chainage."""
import sys
sys.path[:0]=['research']
import numpy as np
from scipy.interpolate import CubicSpline,PchipInterpolator
from scipy.ndimage import gaussian_filter1d as gf
from scipy.spatial import cKDTree
from osm import ws
def length(p):return np.r_[0,np.linalg.norm(np.diff(p,axis=0),axis=1).cumsum()]
routes={
 1:([1235116918,1235775411,1235775410,1235775409,1235775408,1235116920],
    [(0,6),(32,6),(65,12),(112,25.8),(148,20),(190,9),(234,16),(265,21),(287,22),(324,24.5),(370,19),(392,17.7),(411,17),(439,15),(475,13),(502,11.5),(536,9),(565,8.5),(596,6.5),(618,3.2),(650,2),(700,2.5),(734,5.8),(770,6),(999,6)],966,4.3),
 2:([404346939,404347449,404347452,494770464,404347454,494770463],
    [(0,3.3),(12,3.3),(45,10.9),(56,11.4),(80,3.7),(99,6.3),(120,2.7),(145,8.1),(165,11.2),(181,10.4),(201,3.35),(204,3.2),(218,7.6),(237,7.2),(260,6.8),(286,3.5),(311,4),(338,4),(352,5.5),(387,15.5),(399,15.4),(425,6.5),(443,9.2),(470,3.2),(490,6.6),(511,2),(529,5.4),(548,3.1),(569,3.6),(595,3.3),(999,3.3)],610,2.75),
 4:([494352061,494352058,1235110616,494352066,494352406,494973669],
    [(0,1.8),(8,1.85),(70,14.5),(80,14.6),(133,14.1),(198,13.5),(249,13),(270,12.6),(295,8.65),(316,8.6),(360,8.4),(407,8.1),(435,7.9),(466,3.25),(483,3.1),(532,2.5),(597,2.1),(660,1.9),(999,1.8)],0,3.2)}
for k in (3,1,2,4):
 if k==3:
  q=np.linspace(0,82,1641)
  # two quarter turns and short vertical end sections
  r=(41-27.8)/(np.pi/2-1);v=27.8-r;u=np.abs(q-41)
  theta=np.minimum(u/r,np.pi/2)
  p=np.c_[np.sign(q-41)*r*np.sin(theta),0*q,1.45+r*(1-np.cos(theta))+np.maximum(0,u-r*np.pi/2)]
  bank=0*q
 else:
  ids,h,target,blur=routes[k]
  xy=np.vstack([np.array(ws[i][0][:-1]) for i in ids])
  xy=np.vstack([xy,xy[0]])
  d=length(xy)
  print(k,d[-1],d[np.cumsum([0]+[len(ws[i][0])-1 for i in ids])])
  q=np.linspace(0,d[-1],round(d[-1]*12)+1)
  def smooth(x,s):return gf(x[:-1],s*12,axis=0,mode='wrap')
  a=smooth(CubicSpline(d,xy,bc_type='periodic')(q),blur)
  a=np.vstack([a,a[0]])
  a-=(a.min(0)+a.max(0))/2
  z=smooth(PchipInterpolator(*zip(*h))(q),3);z=np.r_[z,z[0]]
  p=np.c_[a,z]
  if target:
   for j in range(5): p[:,:2]*=target/length(p)[-1]
  ang=np.unwrap(np.arctan2(*np.gradient(a,axis=0)[:,::-1].T))
  bank=np.arctan(np.gradient(ang)*12* (24 if k==1 else 9 if k==2 else 0))
  bank=gf(bank,12*(5 if k==1 else 3),mode='wrap')
  bank=np.clip(bank,-(1.04 if k==1 else .63),1.04 if k==1 else .63)
  # check clearances at topographic crossings
  idx=np.arange(0,len(q),12)
  pairs=np.array(list(cKDTree(p[idx,:2]).query_pairs(3.7 if k!=4 else 7.2)))
  pairs=idx[pairs]; dd=np.abs(np.diff(pairs,axis=1)[:,0])
  pairs=pairs[(dd>12*14)&(dd<len(q)-12*14)]
  if len(pairs):
   for a,b in pairs[::max(1,len(pairs)//11)]:print('  near',round(q[a]),round(q[b]),np.round(p[a],1),np.round(p[b],1))
 dist=length(p)
 print("size",k,np.ptp(p,axis=0),dist[-1])
 np.savez('research/route%d.npz'%k,q=q,p=p,bank=bank,dist=dist)
