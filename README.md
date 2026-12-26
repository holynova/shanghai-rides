# Shanghai Rides

[简体中文](README.zh-CN.md) · [Project on GitHub](https://github.com/holynova/shanghai-rides) · [Film and model downloads](https://github.com/holynova/shanghai-rides/releases)

Four short Blender films explore three roller coasters and a river rapids ride at Shanghai Disneyland. See how the track sits inside the scenery, watch a mechanism separate into its components, then follow the route from a passenger’s seat.

[**Watch the films**](https://shanghai-rides.xiaosang.cc/)

![Film selector showing the illuminated track and four ride previews](assets/screenshot.png)

## Pick a ride

| Film | Duration | Look for |
| --- | --- | --- |
| [01 · TRON Lightcycle Power Run](https://shanghai-rides.xiaosang.cc/?ride=1) | 1m 26s | The transition between the outdoor canopy and the indoor course |
| [02 · Seven Dwarfs Mine Train](https://shanghai-rides.xiaosang.cc/?ride=2) | 1m 38s | Two lifts and the suspended mine cart |
| [03 · Rex’s Racer](https://shanghai-rides.xiaosang.cc/?ride=3) | 1m 01s | Repeated passes across the bottom of a U-shaped track |
| [04 · Roaring Rapids](https://shanghai-rides.xiaosang.cc/?ride=4) | 1m 39s | The raft conveyor, flume, waterfall and cave |

Each film starts with an overview. At 6 seconds the scenery comes away. At 18 seconds the assembly separates, followed by a vehicle close-up at 24 seconds. Choose **第一视角** to start at 29 seconds. The final five seconds summarize the ride. The films have Chinese labels and synthesized stereo effects, with no voice-over or music.

The player uses full-length 720p files. Use the numbered [release assets](https://github.com/holynova/shanghai-rides/releases) for higher resolutions and editable Blender files. Match the numeric prefix to the table above.

### Watch on a phone

[<img src="assets/qr.png" alt="QR code for the screening room" width="144">](https://shanghai-rides.xiaosang.cc/)

## Explore the reconstruction

- [Route map](docs/map.png) · [Research notes, references and CSV tracks](docs/research.md)
- [Centreline reconstruction](production/src/route.py) · [Vehicle and camera animation](production/src/render.py) · [Exploded assemblies](production/src/cutaway.py)

To run the gallery with Node.js 22 or later, use the following commands in the repository root. Then open [localhost](http://127.0.0.1:4173/). No external video service is required.

```sh
node scripts/build.mjs
node scripts/serve.mjs
```

To generate an editable 60 fps project, install Blender 5.3 and Python 3 on Windows. With Blender and curl.exe on PATH, run the commands below. The first script fetches the environment lighting and textures from Poly Haven. Replace 1 with the ride number.

```sh
cd production
python src/assets.py
python build.py 1
```

Open the combined file in `production/work/`. The main scene contains the route and vehicle cameras. Insert frames 1–360 from the second scene after frame 1080 of the main scene. The passenger camera begins at frame 1381 in the main scene. The film’s captions and sound are added in post-production. Precomputed route samples are included. Rebuilding the samples with `python src/route.py` also requires NumPy and SciPy.

## Sources and limits

This independent visualization is unaffiliated with Shanghai Disney Resort. Site plans, published ride specifications and observations inform the models. Heights, banking, supports, motion and scenery include estimates. Ride times are condensed. See the [evidence and limitations](docs/research.md) before using measurements.

Map data © [OpenStreetMap contributors](https://www.openstreetmap.org/copyright). The [map extract](production/research/map.osm) and derived route data are available under [ODbL 1.0](https://opendatacommons.org/licenses/odbl/1-0/). Environment maps and scanned materials come from [Poly Haven](https://polyhaven.com/license) under CC0.
