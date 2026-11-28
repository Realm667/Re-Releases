"""Isolated UZDoom compile/runtime checks. Set UTNT_ENGINE and UTNT_IWAD.
Python 3.11+. Every runtime case must reach its completion marker.
"""
import argparse, json, os, pathlib, subprocess, time
from work_paths import codex_root
from zdcmp1_paths import configure_environment, data_root, is_zdcmp1_mod, tool_default
ROOT=pathlib.Path(__file__).resolve().parent.parent

def run_case(engine, iwad, *, root=ROOT, mod=None, mapname=None, addon=None,
             renderer='1', playerclass='Marine', timeout=30, label='load',
             commands=None, settings=(), regression=False, duration=140, quiet=False,
             window_size=(978, 587)):
    source_root=pathlib.Path(root).resolve()
    if source_root == ROOT:
        root=data_root() if is_zdcmp1_mod(mod) else codex_root(source_root)
    else:
        root=source_root
    engine=pathlib.Path(engine).resolve(); iwad=pathlib.Path(iwad).resolve()
    if mod: mod=pathlib.Path(mod).resolve()
    logs=root/'logs'; logs.mkdir(parents=True,exist_ok=True)
    (logs/'saves').mkdir(exist_ok=True)
    config=logs/(label+'.ini')
    width, height = window_size
    config.write_text(f'[GlobalSettings]\nvid_fullscreen=false\nwin_w={width}\nwin_h={height}\n'
                      'vid_vsync=false\nvid_maxfps=120\n')
    args=[str(engine),'-iwad',str(iwad),'-file',str(mod or source_root/'tutnt')]
    if addon: args.append(str(pathlib.Path(addon).resolve()))
    args+=['-config',str(config),'-savedir',str(logs/'saves'),'-noautoload','-nosound','-stdout','-noidle','-rngseed','667']
    if mapname:
        args+=['+vid_fullscreen','false','+vid_preferbackend',str(renderer),'+playerclass',playerclass]
        for name,value in settings: args+=['+'+name,str(value)]
        args+=['+map',mapname]
        cfg=logs/(label+'.cfg')
        cfg.write_text(commands or f'wait {duration}; echo UTNT_TEST_END; screenshot "{(logs/(label+".png")).as_posix()}"; wait 5; quit\n')
        args+=['+exec',cfg.as_posix()]
    else: args+=['+vid_preferbackend',str(renderer),'-norun','-errorlog',label]
    options={}
    if os.name=='nt':
        si=subprocess.STARTUPINFO(); si.dwFlags|=subprocess.STARTF_USESHOWWINDOW; si.wShowWindow=0
        options={'startupinfo':si,'creationflags':subprocess.CREATE_NO_WINDOW}
    start=time.monotonic()
    try:
        # -errorlog always creates log-<name>.txt in the engine working
        # directory. Compile-only checks must keep that sidecar with the logs.
        r=subprocess.run(args,cwd=root if mapname else logs,capture_output=True,timeout=timeout,**options)
        output=(r.stdout+r.stderr).decode(errors='replace'); code=r.returncode
    except subprocess.TimeoutExpired as e:
        output=((e.stdout or b'')+(e.stderr or b'')).decode(errors='replace'); code=-1
    log=logs/(label+'.log'); log.write_text(output,encoding='utf-8')
    errors=[s for s in ('UTNT_ASSERT FAIL','VM execution aborted','errors while parsing','Script error,','Execution could not continue','ACS: Unknown','P_StartScript: Unknown script','mismatched client-side handling','There is a thinker in the fresh list') if s in output]
    if mapname and 'UTNT_TEST_END' not in output: errors.append('missing completion marker')
    if regression and 'UTNT_REGRESSION_COMPLETE' not in output: errors.append('missing regression assertions')
    # POSIX process exit statuses retain only the low 8 bits of Doom's
    # 1337 return value for a successful -norun compile check.
    norun_success = 1337 if os.name == 'nt' else 1337 & 0xff
    success_codes = (0, norun_success) if not mapname else (0,)
    result={'label':label,'ok':code in success_codes and not errors,'exit':code,'seconds':round(time.monotonic()-start,2),'log':str(log),'errors':errors,'assertions':output.count('UTNT_ASSERT PASS')}
    if not quiet: print(json.dumps(result),flush=True)
    return result

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--engine',type=pathlib.Path)
    p.add_argument('--iwad',type=pathlib.Path)
    p.add_argument('--root',type=pathlib.Path,default=ROOT)
    p.add_argument('--mod',type=pathlib.Path)
    p.add_argument('--map',dest='mapname')
    p.add_argument('--addon',type=pathlib.Path)
    p.add_argument('--renderer',choices=('0','1'),default='1')
    p.add_argument('--class',dest='playerclass',default='Marine')
    p.add_argument('--timeout',type=int,default=30)
    p.add_argument('--label',default='load')
    p.add_argument('--exec',dest='cfg',type=pathlib.Path)
    p.add_argument('--regression',action='store_true')
    p.add_argument('--set',dest='settings',action='append',default=[])
    a=vars(p.parse_args()); a['settings']=[s.split('=',1) for s in a['settings']]
    if is_zdcmp1_mod(a['mod']):
        configure_environment()
        engine,iwad=tool_default('engine'),tool_default('iwad')
    else:
        engine=os.environ.get('UTNT_ENGINE',ROOT/'engine/uzdoom.exe')
        iwad=os.environ.get('UTNT_IWAD',r'G:\Entwicklung\DoomDev\DOOM2.WAD')
    a['engine']=a['engine'] or (pathlib.Path(engine) if engine else None)
    a['iwad']=a['iwad'] or (pathlib.Path(iwad) if iwad else None)
    if not a['engine'] or not a['iwad']: p.error('Provide --engine and --iwad or configure the project tools')
    cfg=a.pop('cfg'); a['commands']=cfg.read_text() if cfg else None
    result=run_case(**a)
    if not result['ok']: print(pathlib.Path(result['log']).read_text()[-6000:])
    raise SystemExit(0 if result['ok'] else 1)

if __name__=='__main__': main()
