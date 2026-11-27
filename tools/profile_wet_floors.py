"""Compare two PK3s at the TNT02 lava courtyard during peak rain."""
import argparse
import hashlib
import json
import math
from pathlib import Path
import re
import statistics

from check_engine import ROOT, run_case
from work_paths import codex_root


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for flag in ('engine', 'iwad', 'before', 'after'):
        parser.add_argument('--' + flag, type=Path, required=True)
    parser.add_argument('--repeats', type=int, default=2)
    parser.add_argument('--quality', type=int, choices=(1, 2, 3), default=3)
    parser.add_argument('--reflection-control', action='store_true',
                        help='Also run the final PK3 once with native plane reflections disabled')
    args = parser.parse_args()
    if args.repeats < 1:
        parser.error('--repeats must be positive')
    work = codex_root(ROOT) / 'validation' / 'wet-floor-profile' / 'lava-courtyard' / f'quality-{args.quality}'
    settings = [('weatherfx', 1), ('UTNT_wetsurfaces', 1), ('UTNT_fxquality', args.quality),
                ('vid_vsync', 0), ('vid_maxfps', 0),
                ('use_mouse', 0), ('use_joystick', 0), ('con_notifytime', 0), ('cl_capfps', 0), ('vid_activeinbackground', 1),
                ('vid_lowerinbackground', 0), ('i_pauseinbackground', 0)]
    results = []
    builds = [('before', args.before), ('after', args.after)]
    hashes = {}
    for _, package in builds:
        with package.open('rb') as stream:
            hashes[package] = hashlib.file_digest(stream, 'sha256').hexdigest()
    cases = [(repeat + 1, name, package) for repeat in range(args.repeats)
             for name, package in (builds if repeat % 2 == 0 else reversed(builds))]
    if args.reflection_control:
        cases.append((1, 'after-no-planes', args.after))
    for repeat, name, package in cases:
        label = f'wet-{repeat}-{name}'
        shot = (work / (label + '.png')).as_posix()
        case = run_case(args.engine, args.iwad, root=work, mod=package, mapname='TNT02',
                        addon=ROOT / 'tools/fixtures/wet-performance', renderer='1',
                        label=label, settings=settings + [('gl_plane_reflection', int(name != 'after-no-planes'))],
                        timeout=180,
                        commands=f'god; notarget; wait 1220; screenshot "{shot}"; wait 2; echo UTNT_TEST_END; quit')
        log = Path(case['log']).read_text(encoding='utf-8')
        frames = sorted(float(value) for line in re.findall(r'WETFRAMES([ .0-9]+)', log)
                        for value in line.split())
        counts = re.search(r'WETBENCH eligible=(\d+) active=(\d+) planes=(\d+) checks=(\d+) pos=\(3908\.0,3739\.0,-138\.0\)', log)
        canvas = re.search(r'WETCANVAS surfaces=(\d+) dry=(\d+) drycells=(\d+)', log)
        view = re.search(r'WETVIEW yaw=([.0-9]+) pitch=([.0-9]+) xy=([.0-9]+)', log)
        if not view or max(float(view[1]), float(view[2])) > 1 or float(view[3]) > 3:
            raise SystemExit(f'Camera moved during the sample. See {case["log"]}')
        if not case['ok'] or not counts or not canvas or len(frames) < 20:
            raise SystemExit(f'Incomplete benchmark. See {case["log"]}')
        case.update(max_yaw_error=float(view[1]), max_pitch_error=float(view[2]), max_xy_error=float(view[3]),
                    package_sha256=hashes[package], quality=args.quality, samples=len(frames), eligible=int(counts[1]), reflecting=int(counts[2]),
                    planes=int(counts[3]), exposure_checks=int(counts[4]),
                    surfaces=int(canvas[1]), dry_surfaces=int(canvas[2]), dry_cells=int(canvas[3]),
                    median_ms=statistics.median(frames), p95_ms=frames[math.ceil(.95 * len(frames)) - 1],
                    p99_ms=frames[math.ceil(.99 * len(frames)) - 1])
        print(json.dumps(case), flush=True)
        results.append(case)
        (work / 'results.json').write_text(json.dumps(results, indent=2) + '\n')


if __name__ == '__main__':
    main()
