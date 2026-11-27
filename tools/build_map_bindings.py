"""Refresh map-derived material tables before packaging the editable production tree."""
from contextlib import contextmanager
import hashlib
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import zipfile

import build_environment_fx as environment
from build_definition_tables import generate as generate_definitions
from build_utnt import BuildLock, atomic_write, compile_sources, input_files, snapshot, source_hashes
from work_paths import codex_root

AREA = Path(__file__).resolve().parent / 'area-textures'
RECEIPT = Path('tools/map-bindings.json')
ENV_MANIFEST = Path('tools/environment-manifest.json')


def text_hash(path):
    if path.is_file():
        return hashlib.sha256(path.read_bytes().replace(b'\r\n', b'\n')).hexdigest()
    return None


def inventory(root):
    mod = root / 'tutnt'
    tables = {p.stem.upper(): p for p in (mod / 'areaalign').glob('*.txt')}
    env = json.loads((root / ENV_MANIFEST).read_text()) if (root / ENV_MANIFEST).exists() else {}
    records = {}
    for wad in sorted((mod / 'maps').glob('*.wad')):
        name = wad.stem.upper()
        record = {'map': hashlib.sha256(wad.read_bytes()).hexdigest(),
                  'alignment': text_hash(tables.get(name, mod / 'areaalign' / (name + '.txt')))}
        if name in env:
            record['environment'] = env[name]
            for kind in ('surfaces', 'mechanisms'):
                record[kind] = text_hash(mod / 'environment' / f'{name}-{kind}.txt')
        records[name] = record
    return records


def engine_build(engine):
    """Identify binaries and core data by content, independently of installation path."""
    files = {'executable': engine}
    for name in ('uzdoom.pk3', 'game_support.pk3', 'game_widescreen_gfx.pk3'):
        path = engine.parent / name
        if path.is_file():
            files[name] = path
    result = {}
    for name, path in files.items():
        with path.open('rb') as stream:
            result[name] = hashlib.file_digest(stream, 'sha256').hexdigest()
    return result


def pending_maps(receipt, current, build):
    previous = receipt.get('maps', receipt)
    if receipt.get('engine') != build:
        return sorted(previous.keys() | current.keys())
    return stale_maps(previous, current)


def stale_maps(previous, current):
    return sorted(name for name in current.keys() | previous.keys()
                  if previous.get(name) != current.get(name)
                  or any(value is None for value in current.get(name, {}).values()))


def generated_paths(root, names):
    mod = root / 'tutnt'
    paths = {ENV_MANIFEST, Path('tutnt/TEXTURES.txt'),
             Path('tutnt/textures/definitions/TEXTURES.environment-generated')}
    for pattern in ('materials/environment/EV*.png', 'shaders/environment/combined-*.fp'):
        paths.update(p.relative_to(root) for p in mod.glob(pattern))
    for file in ('material-bindings.gldefs', 'terrain-aliases.txt', 'snowtextures.txt'):
        paths.add(Path('tutnt/environment') / file)
    for p in (mod / 'areaalign').glob('*.txt'):
        if p.stem.upper() in names:
            paths.add(p.relative_to(root))
    for name in names:
        for kind in ('surfaces', 'mechanisms'):
            paths.add(Path('tutnt/environment') / f'{name}-{kind}.txt')
    return paths


@contextmanager
def engine_package(stage, work):
    # A single archive avoids rescanning thousands of loose files on every map load.
    package = work / 'bindings-test.pk3'
    try:
        with zipfile.ZipFile(package, 'w', zipfile.ZIP_STORED) as archive:
            for path in input_files(stage):
                archive.write(path, path.relative_to(stage / 'tutnt'))
        yield package
    finally:
        package.unlink(missing_ok=True)


def prepare_material_dependencies(root, stage, iwad):
    """Sky-edge materials reference organic and wet aliases. Verify their final definitions together."""
    from build_organic_materials import generate as generate_organic
    from build_sky_edges import generate as generate_sky_edges

    organic = Path('tools/organic-materials/generated.json')
    sky = Path('tools/sky-edges-outputs.json')
    sources = [*root.glob('tools/material*_geometry.py'), root / 'tools/build_organic_materials.py',
               root / 'tools/organic-materials/materials.json', root / 'tools/artwork/area-textures/materials.json']
    for path in [*sources, root / organic, root / sky]:
        if path.is_file():
            target = stage / path.relative_to(root)
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(path, target)
    generate_organic(stage, iwad=iwad)
    generate_sky_edges(stage)
    # The flattened TEXTURES entry also participates in the organic material cache key.
    definitions = generate_definitions(stage)
    if 'TEXTURES.txt' in definitions['updated']:
        generate_organic(stage, iwad=iwad)

    outputs = {organic, sky, Path('tools/sky-edges-manifest.json')}
    for folder in (root, stage):
        owned = []
        if (folder / organic).exists():
            owned.extend(json.loads((folder / organic).read_text())['outputs'])
        if (folder / sky).exists():
            owned.extend(json.loads((folder / sky).read_text()))
        for name in owned:
            path = Path(name)
            if not path.is_relative_to('tutnt') or '..' in path.parts:
                if name == 'tools/sky-edges-manifest.json':
                    continue
                raise ValueError(f'Unexpected material output path: {name}')
            outputs.add(path)
    return outputs


def refresh(root, check, engine, iwad, acc, *, allow_offline=False):
    root = Path(root)
    receipt = root / RECEIPT
    previous = json.loads(receipt.read_text()) if receipt.exists() else {}
    current = inventory(root)
    if engine.is_file():
        build = engine_build(engine)
    elif allow_offline and previous.get('engine'):
        build = previous['engine']
    else:
        raise RuntimeError('Set UTNT_ENGINE to the UZDoom executable to check map bindings.')
    stale = pending_maps(previous, current, build)
    if previous.get('engine') != build:
        print('New UZDoom build or legacy map receipt. All maps require verification.', flush=True)
    if not stale:
        print('Map bindings current.', flush=True)
        return
    if check:
        raise RuntimeError('Stale map bindings: ' + ', '.join(stale) + '. Run tutnt_build.bat.')
    if not engine.is_file() or not iwad.is_file():
        raise RuntimeError('Refreshing map bindings requires UTNT_ENGINE and UTNT_IWAD.')
    print('Refreshing map bindings: ' + ', '.join(stale), flush=True)
    workspace = codex_root(root) / 'work' / 'map-bindings'
    workspace.mkdir(parents=True, exist_ok=True)
    with BuildLock(workspace / 'refresh'), snapshot(root) as (stage, hashes, _):
        # Refuse to publish an older snapshot if another build or mapper intervened.
        if inventory(root) != current:
            raise RuntimeError('Map bindings changed before refresh. Run the build again.')
        (stage / 'tools').mkdir()
        shutil.copyfile(root / 'tools/definition-layout.json', stage / 'tools/definition-layout.json')
        active = [name for name in stale if name in current]
        mod = stage / 'tutnt'
        tables = {p.stem.upper(): p for p in (mod / 'areaalign').glob('*.txt')}
        for name in set(stale) - set(active):
            if name in tables:
                tables[name].unlink()
            for kind in ('surfaces', 'mechanisms'):
                (mod / 'environment' / f'{name}-{kind}.txt').unlink(missing_ok=True)
        work = Path(tempfile.mkdtemp(prefix='run-', dir=workspace))
        print('Map binding verification logs: ' + str(work), flush=True)
        if active:
            sys.path.insert(0, str(AREA))
            from area_maps import read
            from rebuild import measure_tables
            for filename in ('materials.json', 'legacy.json'):
                shutil.copyfile(root / 'tools/artwork/area-textures' / filename, work / filename)
            baseline = work / 'baseline/tutnt/maps'
            baseline.mkdir(parents=True)
            maps = {}
            for wad in (mod / 'maps').glob('*.wad'):
                name = wad.stem.upper()
                if name in active:
                    maps[name] = read(wad)
                    shutil.copyfile(wad, baseline / wad.name.lower())
            (work / 'map-data.json').write_text(json.dumps(maps))
            compile_sources(stage, acc)
            info = mod / 'MAPINFO.txt'
            original = info.read_bytes()
            handler = b'gameinfo { AddEventHandlers = "UTNT_AreaTextures" }'
            if original.count(handler) != 1:
                raise ValueError('Cannot isolate the area handler for geometry measurement.')
            info.write_bytes(original.replace(handler, b''))
            with engine_package(stage, work) as package:
                measure_tables(work, active, engine, iwad, package)
            info.write_bytes(original)
            (mod / 'areaalign').mkdir(exist_ok=True)
            for name in active:
                dest = tables.get(name, mod / 'areaalign' / f'{name}.txt')
                shutil.copyfile(work / 'addon/areaalign' / f'{name}.txt', dest)
        environment.generate_bindings(stage)
        environment.check(stage)
        environment.verify_tables(stage)
        generate_definitions(stage)
        dependencies = prepare_material_dependencies(root, stage, iwad)
        if active:
            with engine_package(stage, work) as package:
                subprocess.run([sys.executable, '-B', str(AREA / 'verify.py'), '--root', str(stage),
                                '--output', str(work / 'verification'), '--reference-geometry', str(work / 'logs'),
                                '--engine', str(engine), '--iwad', str(iwad), '--mod', str(package), '--renderer', '1',
                                '--maps', *active], check=True)
        updated = inventory(stage)
        # Compilation is snapshot-only. Fingerprint the mapper's source WAD.
        for name in updated:
            updated[name]['map'] = current[name]['map']
        if any(updated[name] != current[name] for name in current.keys() - set(stale)):
            raise RuntimeError('Regeneration would also alter bindings for an unchanged map.')
        if engine_build(engine) != build or source_hashes(root) != hashes or inventory(root) != current:
            raise RuntimeError('Sources changed during binding verification. Run the build again.')
        for rel in sorted(generated_paths(stage, stale) | generated_paths(root, stale) | dependencies):
            dest, candidate = root / rel, stage / rel
            if not candidate.exists():
                dest.unlink(missing_ok=True)
                continue
            data = candidate.read_bytes()
            if dest.exists():
                old = dest.read_bytes()
                if old == data or (rel.suffix != '.png' and old.replace(b'\r\n', b'\n') == data.replace(b'\r\n', b'\n')):
                    continue
            dest.parent.mkdir(parents=True, exist_ok=True)
            atomic_write(dest, data)
        if inventory(root) != updated:
            raise RuntimeError('Published binding tables differ from the verified snapshot.')
        atomic_write(receipt, (json.dumps({'engine': build, 'maps': updated}, indent=2, sort_keys=True) + '\n').encode())

        # Keep the engine logs and results; the planner inputs can be reproduced.
        if active:
            for path in baseline.glob('*.wad'):
                path.unlink()
            for name in ('map-data.json', 'plan.json'):
                (work / name).unlink()


def check_snapshot(stage, root, engine, *, allow_offline=False):
    for rel in (ENV_MANIFEST, RECEIPT):
        target = stage / rel
        target.parent.mkdir(exist_ok=True)
        shutil.copyfile(root / rel, target)
    previous = json.loads((stage / RECEIPT).read_text())
    build = previous.get('engine') if allow_offline and not engine.is_file() else engine_build(engine)
    stale = pending_maps(previous, inventory(stage), build)
    if stale:
        raise RuntimeError('Map bindings changed before packaging: ' + ', '.join(stale))
