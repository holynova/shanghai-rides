"""Embed the exploded study as a second native scene in the source .blend."""
import bpy as B,sys
from pathlib import Path
k=int(sys.argv[-1])
title=['','Lightcycle','MineTrain','Racer','Rapids'][k];name=['','创极速光轮','七个小矮人矿山车','抱抱龙冲天赛车','雷鸣山漂流'][k]
s=B.context.scene;s.name='01 · '+name+' · 路线与乘坐'
assert len(B.data.scenes)==1
with B.data.libraries.load(str(Path('work',str(k),'parts.blend').absolute()),link=False)as(src,dst):
 dst.scenes=src.scenes
study=dst.scenes[0]
study.name='02 · '+name+' · 部件分解';study.use_fake_user=True
study.render.filepath='//../work/%d/parts'%k
study.timeline_markers.new('分层展示',frame=138)
s.render.filepath='//../work/%d/f'%k
for i,z in enumerate(sorted(s.timeline_markers,key=lambda x:x.frame)):
 z.name=['全景','结构拆解','载具特写','第一视角','收尾'][i]
s.frame_set(1);study.frame_set(163)
for scene in [s,study]:
 scene['项目说明']='根据公开资料制作的非官方结构示意。标高、车速、支撑和布景均含推测。项目目录附研究说明。'
 scene['剪辑顺序']='先播放场景 01 的 1–1080 帧，插入场景 02 的 1–360 帧，再接场景 01 从 1081 帧至结束。'
B.data.texts.new('阅读说明.txt').write(name+'\n\n'+s['项目说明']+'\n\n'+s['剪辑顺序']+'\n\n车载相机从主场景第 1381 帧开始。成片另含中文图解、定位标记与后期音效。\n\n环境光和实物扫描纹理来自 Poly Haven（CC0）。详见研究与重建说明。\nMap data © OpenStreetMap contributors · ODbL 1.0 · https://www.openstreetmap.org/copyright\n')
for im in B.data.images:
 if im.source=='FILE' and im.users>0 and not im.packed_file:im.pack()
assert not [x.name for x in B.data.images if x.users>0 and x.source=='FILE' and not x.packed_file]
assert all(x.render.fps==60 and x.render.resolution_x==3840 and x.render.resolution_y==2160 for x in (s,study))
s.render.use_overwrite=True
B.context.preferences.filepaths.save_version=0
B.ops.wm.save_as_mainfile(filepath=str(Path('work',title+'.blend').absolute()),compress=True,relative_remap=False)
print('Packed',k,len(B.data.scenes),len(study.objects),len(s.objects))
