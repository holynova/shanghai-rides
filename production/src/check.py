from mathutils.bvhtree import BVHTree
def collision():
 hit={}
 eyes=[(cine(i/fps,position(i/fps))[0],round(at(position(i/fps)),1))for i in range(start*fps,end*fps)]
 for g,coll in groups.items():
  if g.startswith('Botanical') or g in ('Highlight','Site') or g in pivots:continue
  for ob in coll.objects:
   if ob.type!='MESH':continue
   tr=BVHTree.FromPolygons([x.co for x in ob.data.vertices],[face.vertices[:] for face in ob.data.polygons])
   for eye,d in eyes:
    if tr.find_nearest(eye,.37)[0]!=None:hit.setdefault(ob.name,[]).append(d)
 for name,entries in hit.items():print('Clearance',name,len(entries),entries[:20],flush=True)
collision()
