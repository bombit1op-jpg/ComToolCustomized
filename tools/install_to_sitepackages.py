"""Copy customized files into site-packages COMTool (backs up originals first).

Usage:
    python tools/install_to_sitepackages.py
Run with the Python interpreter whose COMTool installation you want to update.
After running, fully close and restart all running comtool instances.
"""
import pathlib
import shutil
import sys
import sysconfig

FILES = [
    "main2.py",
    "plugins/dbg.py",
    "plugins/graph_widgets.py",
    "plugins/protocol.py",
    "plugins/terminal.py",
]


def main():
    repo_pkg = pathlib.Path(__file__).resolve().parents[1] / "COMTool"
    site_pkg = pathlib.Path(sysconfig.get_path("purelib")) / "COMTool"
    if not (site_pkg / "plugins" / "terminal.py").exists():
        sys.exit(f"COMTool not found in {site_pkg}. Install it first: pip install comtool==3.4.1")

    backup_root = site_pkg.parent / ("COMTool_backup_before_custom")
    for rel in FILES:
        dst = site_pkg / rel
        bak = backup_root / rel
        bak.parent.mkdir(parents=True, exist_ok=True)
        if not bak.exists():
            shutil.copy2(dst, bak)
        shutil.copy2(repo_pkg / rel, dst)
        print(f"installed {rel} -> {dst}")
    print(f"Original backups saved in: {backup_root}")
    print("Fully restart comtool to load changes.")


if __name__ == "__main__":
    main()
