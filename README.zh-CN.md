# 轨迹放映室 · 上海迪士尼的三座过山车与一条漂流水道

[English](README.md) · [GitHub 仓库](https://github.com/holynova/shanghai-rides) · [影片与模型下载](https://github.com/holynova/shanghai-rides/releases)

过山车冲出门洞后，轨道怎样绕回室内？矿车经过弯道时，车厢靠什么摆动？四部 Blender 短片先展示完整场景，再移开布景、拆开机械部件，最后把镜头放到乘客眼前，沿线路走一遍。

[**进入轨迹放映室**](https://shanghai-rides.xiaosang.cc/)

![轨迹放映室的创极速光轮封面和四部影片选集](assets/screenshot.png)

## 选一条线路

| 影片 | 片长 | 观察重点 |
| --- | --- | --- |
| [01 · 创极速光轮](https://shanghai-rides.xiaosang.cc/?ride=1) | 1 分 26 秒 | 膜顶下的室外爬升和室内多层轨道如何衔接 |
| [02 · 七个小矮人矿山车](https://shanghai-rides.xiaosang.cc/?ride=2) | 1 分 38 秒 | 两次链条提升与悬挂式车斗 |
| [03 · 抱抱龙冲天赛车](https://shanghai-rides.xiaosang.cc/?ride=3) | 1 分 01 秒 | 赛车如何反复经过 U 形轨道的谷底 |
| [04 · 雷鸣山漂流](https://shanghai-rides.xiaosang.cc/?ride=4) | 1 分 39 秒 | 输送带、河槽、瀑布与洞内水道 |

片头是全景。第 6 秒移开布景，第 18 秒展示部件分解，第 24 秒切到载具特写。选择 **第一视角** 可以直接跳到第 29 秒开始乘坐。最后 5 秒回顾项目数据。影片只有中文标注和模拟现场的立体声音效，无旁白、无配乐。

网页播放完整的 720p 影片。需要高清版本或可编辑的 Blender 工程时，打开 [Releases](https://github.com/holynova/shanghai-rides/releases)，按表中的编号选择对应文件。

### 手机观看

[<img src="assets/qr.png" alt="扫码观看四部影片" width="144">](https://shanghai-rides.xiaosang.cc/)

## 查看模型与线路

[园区线路总图](docs/map.png) 和 [研究说明](docs/research.md) 列出各条线路的公开资料、中心线表格和推算依据。代码分别处理[轨迹生成](production/src/route.py)、[车辆与镜头运动](production/src/render.py)和[部件分解](production/src/cutaway.py)。

### 本地播放

使用 Node.js 22 或更新版本，在仓库根目录执行以下命令，然后访问[本地放映室](http://127.0.0.1:4173/)。影片在仓库内，播放器支持按章节跳转。

```sh
node scripts/build.mjs
node scripts/serve.mjs
```

### 重建 60 帧工程

在 Windows 上安装 Python 3 和 Blender 5.3，确保命令行能找到 Blender 与 curl.exe。先从 Poly Haven 下载环境光和材质，再把最后一行的编号换成 1 至 4 中的一项。

```sh
cd production
python src/assets.py
python build.py 1
```

打开 `production/work/` 下生成的合并工程。主场景第 1080 帧后插入第二场景的第 1 至 360 帧，再从主场景第 1081 帧继续。车载镜头从主场景第 1381 帧开始。中文标注、定位图和声音在后期合成。仓库已包含轨迹采样，重新执行 `python src/route.py` 生成采样时另需安装 NumPy 和 SciPy。

## 数据与使用边界

本项目独立制作，与上海迪士尼度假区无隶属关系。线路参考公开地图、项目资料和可见构造。标高、倾角、支撑、速度变化和布景含推算，片中乘坐时间经过压缩。具体依据和不确定性见[研究说明](docs/research.md)。

地图数据 © [OpenStreetMap 贡献者](https://www.openstreetmap.org/copyright)。[地图摘录](production/research/map.osm)与派生轨迹数据按 [ODbL 1.0](https://opendatacommons.org/licenses/odbl/1-0/) 提供。环境贴图与扫描材质来自 [Poly Haven](https://polyhaven.com/license)，采用 CC0。
