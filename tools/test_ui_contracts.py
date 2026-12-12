"""Verify the chapter migration preserves every geometry lump and the current ending sequences."""
import hashlib,json,re
from build_utnt import ROOT,read_wad
contract=json.loads((ROOT/'tools/ui-regression-tests/contracts.json').read_text())
_,entries=read_wad(ROOT/'tutnt/maps/intermap.wad')
geometry={n.rstrip(b'\0').decode():hashlib.sha256(b).hexdigest() for n,b in entries if n.rstrip(b'\0') not in (b'SCRIPTS',b'BEHAVIOR')}
assert geometry==contract['geometry'],'INTERMAP geometry/resource contract changed'
source=next(b for n,b in entries if n.rstrip(b'\0')==b'SCRIPTS').decode().replace('\r','')

def digest(text):
    return hashlib.sha256(re.sub(r'\s+','',text).encode()).hexdigest()

# The ending moved from ACS 254/251 to a viewport-aware ZScript panorama.
# Keep the original geometry contract and independently pin both halves of the migration.
chapter=(ROOT/'tutnt/zscript/UTNT_Chapter.zc').read_text()
assert 'script 250 (void)' in source and 'script 255 (void)' in source
assert digest(source[source.index('script 250 (void)'):])==contract['ending_acs_sha256'],'Ending or travel ACS changed'
assert 'Delay(70);\n    Teleport_Newmap(nextmap,0);' in source
assert 'DrawEndingPanorama(level.time-start+frac,chapter.Episode==10);' in chapter
panorama=chapter.split('static void DrawEndingPanorama(',1)[1].split('\n    }',1)[0]
assert digest(panorama)==contract['ending_panorama_sha256'],'Ending panorama changed'
print(f'PASS: {len(geometry)} non-script lumps, ending ACS, panorama and travel timing preserved.')
