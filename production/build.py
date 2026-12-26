"""Build the editable 60 fps scenes without rendering thousands of frames."""
from pathlib import Path
import argparse,os,subprocess
cli=argparse.ArgumentParser(description=__doc__)
cli.add_argument('ride',type=int,choices=range(1,5))
cli.add_argument('--blender',default='blender')
args=cli.parse_args()
os.chdir(Path(__file__).resolve().parent)
k=str(args.ride)
for d in ('models','assets','work',f'work/{k}'):Path(d).mkdir(exist_ok=True)
name=['','Lightcycle','MineTrain','Racer','Rapids'][args.ride]+'.blend'
if (Path('models')/name).exists():raise SystemExit('An existing scene has this name. Move your edits before rebuilding.')
def run(script,*flags,scene='--factory-startup'):
 subprocess.run([args.blender,'-b',scene,'--python-exit-code','1','-P','src/'+script+'.py','--',k,*flags],check=True)
run('render','make')
run('cutaway','make')
run('pack',scene='models/'+name)
print('Combined scenes:',Path('work',name).resolve())
