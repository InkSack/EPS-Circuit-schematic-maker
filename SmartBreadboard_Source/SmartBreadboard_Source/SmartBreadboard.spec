# Build with .venv\Scripts\python.exe -m PyInstaller --clean --noconfirm SmartBreadboard.spec
from pathlib import Path
import PySide6
from PyInstaller.utils.hooks import copy_metadata

qt = Path(PySide6.__file__).parent
platform = qt / 'plugins' / 'platforms' / 'qwindows.dll'
assert platform.exists(), 'Windows Qt platform plugin missing'
a = Analysis(['run_app.py'], pathex=[SPECPATH],
    binaries=[(str(platform), 'PySide6/plugins/platforms')],
    datas=[('README.md', '.'), ('THIRD_PARTY.md', '.')]
          + copy_metadata('PySide6') + copy_metadata('PySide6-Essentials')
          + copy_metadata('shiboken6'),
    hiddenimports=[], hookspath=[], hooksconfig={}, runtime_hooks=[],
    excludes=['PySide6.QtWebEngineCore', 'PySide6.QtQml', 'PySide6.QtQuick'],
    noarchive=False)
pyz = PYZ(a.pure)
exe = EXE(pyz, a.scripts, [], exclude_binaries=True, name='SmartBreadboard',
    debug=False, bootloader_ignore_signals=False, strip=False, upx=False, console=False)
coll = COLLECT(exe, a.binaries, a.datas, strip=False, upx=False, name='SmartBreadboard')
