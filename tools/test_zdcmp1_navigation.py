"""Native MAP01 route, teleporter, collision and HUD checks."""

import argparse
import os
from pathlib import Path
import sys
import tempfile
import zipfile

from check_engine import ROOT
from zdcmp1_paths import run_case
from zdcmp1_paths import configure_environment, temporary_root


def main():
    configure_environment()
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--engine", default=os.environ.get("UTNT_ENGINE"),
                        required=not os.environ.get("UTNT_ENGINE"))
    parser.add_argument("--iwad", default=os.environ.get("UTNT_IWAD"),
                        required=not os.environ.get("UTNT_IWAD"))
    parser.add_argument("--mod", type=Path, default=ROOT / "zdcmp1")
    parser.add_argument("--renderer", choices=("0", "1"), default="1")
    args = parser.parse_args()
    with tempfile.TemporaryDirectory(dir=temporary_root()) as directory:
        addon = Path(directory) / "navigation.pk3"
        with zipfile.ZipFile(addon, "w") as archive:
            archive.write(ROOT / "tools/zdcmp1-tests/navigation.zc", "zscript.zc")
            archive.writestr("mapinfo.txt", 'gameinfo { AddEventHandlers="ZDCNavigationCheck", "ZDCNavigationUICheck" }\n')
        script = "unbindall; con_notifytime 0; language de; wait 35; "
        if sys.platform == "darwin":
            script += "vid_hidpi false; wait 35; "
        script += (
            "ZDCMP1_hintnotifications false; wait 40; "
            "netevent zdcnavseed; wait 10; netevent zdc_hintpin 0; wait 5; "
            "netevent zdcnavpincheck; wait 5; netevent zdc_hintpin 0; wait 5; "
            "netevent zdcnavunpincheck; wait 40; screenshot logs/zdc-navigation-hud.png; wait 5; "
            "netevent zdcnavturn; wait 40; screenshot logs/zdc-navigation-turned.png; "
            # Let queued game commands finish before saving and after restoring.
            "save zdc-nav; wait 35; load zdc-nav; wait 40; netevent zdcnavsaved; wait 40; "
            "event zdcnavui; ZDCMP1_wayfinding false; wait 40; event zdcnavoff; "
            "screenshot logs/zdc-navigation-off.png; wait 5; "
            "netevent zdcnavspawn; wait 40; "
            "echo UTNT_REGRESSION_COMPLETE; echo UTNT_TEST_END; quit\n"
        )
        result = run_case(args.engine, args.iwad, mod=args.mod, addon=addon, mapname="MAP01",
                          renderer=args.renderer, playerclass="ZDCMPPlayer",
                          label=f"zdc-navigation-{args.renderer}", timeout=60,
                          regression=True, commands=script, window_size=(1280, 720),
                          settings=[("use_mouse", False), ("use_joystick", False),
                                    ("i_pauseinbackground", False), ("vid_activeinbackground", True)])
        if not result["ok"] or result["assertions"] != 24:
            print(Path(result["log"]).read_text()[-9000:])
            return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
