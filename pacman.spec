a = Analysis(
    ['pac-man.py'],
    datas=[
        ('design/sprites/png', 'design/sprites/png'),
        ('config.json', '.'),
    ],
)
pyz = PYZ(a.pure)

exe = EXE(
    pyz,
    a.scripts,
    a.binaries,
    a.datas,
    name='pacman',
    console=False,
)