"""Encode the four complete web editions from the local 1080p masters."""
import subprocess,tempfile,sys
from pathlib import Path
here=Path(__file__).resolve().parents[1]
source=Path(sys.argv[1]).resolve()
for i,secs in enumerate([86,98,61,99],1):
 clip=next(source.glob(f'0{i}-*.mp4'))
 dst=here/f'site/media/ride-{i}.mp4'
 kbps=int(23.1*8192/secs)-150
 with tempfile.TemporaryDirectory() as temp:
  cmd=['ffmpeg','-nostdin','-y','-hide_banner','-loglevel','error','-i',str(clip),'-map','0:v:0','-filter_threads','2','-vf','scale=1280:720:flags=lanczos,setsar=1','-c:v','libx264','-threads','5','-preset','slow','-g','48','-keyint_min','12','-force_key_frames',f'0,6,18,24,29,{secs-5}','-pix_fmt','yuv420p','-b:v',str(kbps)+'k','-passlogfile',str(Path(temp)/'encode')]
  subprocess.run(cmd+['-pass','1','-an','-f','null','-'],check=True)
  subprocess.run(cmd+['-pass','2','-map','0:a:0','-map_chapters','0','-c:a','aac','-b:a','128k','-movflags','+faststart',str(dst)],check=True)
  print(dst,dst.stat().st_size,flush=True)
  assert dst.stat().st_size<25*1024**2
