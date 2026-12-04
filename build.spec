# -*- mode: python ; coding: utf-8 -*-
"""Build a native folder distribution with assets and editable config."""
from pathlib import Path
import shutil

root = Path(SPECPATH)
a = Analysis(
    [str(root / "pac-man.py")],
    pathex=[str(root)],
    binaries=[],
    datas=[
        (str(root / "design" / "sprites" / "png"), "design/sprites/png"),
        (str(root / "design" / "fonts" / "OFL.txt"), "licenses"),
    ],
    hiddenimports=["mazegenerator"],
    hookspath=[],
    runtime_hooks=[],
    excludes=["pytest", "mypy", "flake8"],
    noarchive=False,
)
pyz = PYZ(a.pure)
exe = EXE(
    pyz, a.scripts, [],
    exclude_binaries=True,
    name="PacMan42",
    debug=False,
    strip=False,
    upx=False,
    console=True,
)
coll = COLLECT(
    exe, a.binaries, a.datas,
    strip=False, upx=False, name="PacMan42",
)

# Put the required config and project instructions beside the executable.
output = Path(DISTPATH) / "PacMan42"
shutil.copy2(root / "README.md", output / "README.md")
shutil.copy2(root / "config.json", output / "config.json")
