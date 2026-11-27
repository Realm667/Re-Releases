"""Regression coverage for incremental map binding refresh and snapshot validation."""
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

from build_map_bindings import RECEIPT, check_snapshot, engine_build, inventory, refresh, stale_maps


class MapBindingsTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        mod = self.root / 'tutnt'
        for folder in ('maps', 'areaalign', 'environment'):
            (mod / folder).mkdir(parents=True)
        (self.root / 'tools').mkdir()
        for name in ('tnt01', 'tnt02'):
            (mod / 'maps' / (name + '.wad')).write_bytes(name.encode())
            (mod / 'areaalign' / (name + '.txt')).write_bytes(b'H|0|0|0|0|0\n')
        (self.root / 'tools/environment-manifest.json').write_text('{}')
        self.initial = inventory(self.root)
        self.engine = self.root / 'uzdoom.exe'
        self.engine.write_bytes(b'engine version A')
        self.receipt = {'maps': self.initial, 'engine': engine_build(self.engine)}
        (self.root / RECEIPT).write_text(json.dumps(self.receipt))

    def test_unchanged_maps_skip_measurement(self):
        with patch('build_map_bindings.snapshot', side_effect=AssertionError):
            refresh(self.root, False, self.engine, None, None)

    def test_changed_map_check_only_preserves_tables(self):
        table = self.root / 'tutnt/areaalign/tnt02.txt'
        old = table.read_bytes()
        (self.root / 'tutnt/maps/tnt02.wad').write_bytes(b'edited geometry')
        self.assertEqual(stale_maps(self.initial, inventory(self.root)), ['TNT02'])
        with self.assertRaisesRegex(RuntimeError, 'Stale map bindings: TNT02'):
            refresh(self.root, True, self.engine, None, None)
        self.assertEqual(table.read_bytes(), old)

    def test_engine_and_core_changes_invalidate_every_map(self):
        for update in (lambda: self.engine.write_bytes(b'engine version B'),
                       lambda: (self.root / 'uzdoom.pk3').write_bytes(b'updated core')):
            self.engine.write_bytes(b'engine version A')
            update()
            with self.assertRaisesRegex(RuntimeError, 'Stale map bindings: TNT01, TNT02'):
                refresh(self.root, True, self.engine, None, None)
            self.assertEqual(json.loads((self.root / RECEIPT).read_text()), self.receipt)

    def test_identical_engine_in_another_directory_is_current(self):
        moved = self.root / 'alternate' / 'uzdoom.exe'
        moved.parent.mkdir()
        moved.write_bytes(self.engine.read_bytes())
        refresh(self.root, True, moved, None, None)

    def test_offline_mode_requires_a_verified_receipt_and_unchanged_maps(self):
        self.engine.unlink()
        refresh(self.root, True, self.engine, None, None, allow_offline=True)
        (self.root / 'tutnt/maps/tnt02.wad').write_bytes(b'new map')
        with self.assertRaisesRegex(RuntimeError, 'Stale map bindings: TNT02'):
            refresh(self.root, True, self.engine, None, None, allow_offline=True)
        (self.root / RECEIPT).write_text(json.dumps(self.initial))
        with self.assertRaisesRegex(RuntimeError, 'Set UTNT_ENGINE'):
            refresh(self.root, True, self.engine, None, None, allow_offline=True)

    def test_engine_change_between_refresh_and_snapshot(self):
        import shutil
        stage = self.root / 'stage'
        shutil.copytree(self.root / 'tutnt', stage / 'tutnt')
        self.engine.write_bytes(b'engine version B')
        with self.assertRaisesRegex(RuntimeError, 'before packaging: TNT01, TNT02'):
            check_snapshot(stage, self.root, self.engine)

    def test_legacy_receipt_requires_verification(self):
        (self.root / RECEIPT).write_text(json.dumps(self.initial))
        with self.assertRaisesRegex(RuntimeError, 'Stale map bindings: TNT01, TNT02'):
            refresh(self.root, True, self.engine, None, None)

    def test_missing_and_removed_maps(self):
        (self.root / 'tutnt/areaalign/tnt01.txt').unlink()
        (self.root / 'tutnt/maps/tnt02.wad').unlink()
        self.assertEqual(stale_maps(self.initial, inventory(self.root)), ['TNT01', 'TNT02'])

    def test_snapshot_saved_after_refresh_is_rejected(self):
        import shutil
        stage = self.root / 'stage'
        shutil.copytree(self.root / 'tutnt', stage / 'tutnt')
        check_snapshot(stage, self.root, self.engine)
        (stage / 'tutnt/maps/tnt01.wad').write_bytes(b'newer map')
        with self.assertRaisesRegex(RuntimeError, 'before packaging: TNT01'):
            check_snapshot(stage, self.root, self.engine)


if __name__ == '__main__':
    unittest.main()
