"""Reproduce stable shader frame samples and pack the selected poison sprite sheet.
Source artwork is retained under tools/artwork/tester-effects; no AI generation runs here.
"""
from png_storage import preserve_png
from pathlib import Path
import argparse,io,struct
from PIL import Image,PngImagePlugin
from build_custom_brightmaps import Artwork,png
ROOT=Path(__file__).resolve().parents[1]
def generate(root=ROOT,check=False,iwad=Path('G:/Entwicklung/DoomDev/DOOM2.WAD')):
 ROOT=Path(root)
 art=Artwork(ROOT,iwad); outputs={}
 for name in ('FIRELAVA','FIRELAV2','FIRELAV3','FIREWALL','FIREWALA','FIREWALB','FIREMAG1','FIREMAG2','FIREMAG3'):
  outputs[ROOT/f'tutnt/materials/fire-surfaces/{name.lower()}.png']=png(art.image(name))
 # The three original emissive masks share UVs. Sample them in one lookup.
 masks=[Image.open(ROOT/f'tutnt/materials/brightmaps/reference/texture-firemag{i}.png').convert('L') for i in (1,2,3)]
 packed=Image.merge('RGB',masks)
 packed.info.clear()
 outputs[ROOT/'tutnt/materials/fire-surfaces/firemag-masks.png']=png(packed)
 sheet=Image.open(ROOT/'tools/artwork/tester-effects/poison-spores-source.png').convert('RGBA')
 assert sheet.size==(1536,1024)
 for i in range(8):
  x=(i%4)*384;y=(i//4)*512
  frame=sheet.crop((x,y,x+384,y+512)).resize((96,128),Image.Resampling.LANCZOS)
  info=PngImagePlugin.PngInfo();info.add(b'grAb',struct.pack('>ii',48,64));out=io.BytesIO()
  frame.save(out,format='PNG',pnginfo=info,optimize=True)
  outputs[ROOT/f'tutnt/sprites/projs/poison/UPZN{chr(65+i)}0.png']=out.getvalue()
 for path,data in outputs.items():
  data=preserve_png(path,data)
  if check:
   if not path.exists() or path.read_bytes()!=data:raise ValueError('Stale effect artwork: '+str(path))
  else:path.parent.mkdir(parents=True,exist_ok=True);path.write_bytes(data)
 print(f'{len(outputs)} effect artwork files '+('verified' if check else 'written'))
if __name__=='__main__':
 p=argparse.ArgumentParser(description=__doc__);p.add_argument('--check',action='store_true');p.add_argument('--iwad',type=Path,default=Path('G:/Entwicklung/DoomDev/DOOM2.WAD'));a=p.parse_args();generate(check=a.check,iwad=a.iwad)
