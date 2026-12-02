# -*- mode: python ; coding: utf-8 -*-
import os
import glob
from PyInstaller.utils.hooks import collect_all

block_cipher = None

# Collect all for numba, llvmlite, cv2, imageio_ffmpeg
numba_datas, numba_binaries, numba_hiddenimports = collect_all('numba')
llvmlite_datas, llvmlite_binaries, llvmlite_hiddenimports = collect_all('llvmlite')
cv2_datas, cv2_binaries, cv2_hiddenimports = collect_all('cv2')
ffmpeg_datas, ffmpeg_binaries, ffmpeg_hiddenimports = collect_all('imageio_ffmpeg')

# Find VC Runtime DLLs in PySide6 package
pyside6_dir = os.path.join('.venv', 'Lib', 'site-packages', 'PySide6')
dll_files = glob.glob(os.path.join(pyside6_dir, '*140*.dll'))
vc_binaries = [(dll, '.') for dll in dll_files]

# Bundle the OFL pixel fonts shared with StegoPlayer's retro UI
font_files = []
for font_name in ('Cubic_11.ttf', 'PixelifySans.ttf', 'OFL.txt'):
    fp = os.path.join('src', 'assets', 'fonts', font_name)
    if os.path.exists(fp):
        font_files.append((fp, 'assets/fonts'))

datas = numba_datas + llvmlite_datas + cv2_datas + ffmpeg_datas + font_files
binaries = vc_binaries + numba_binaries + llvmlite_binaries + cv2_binaries + ffmpeg_binaries
hiddenimports = ['stego_facade', 'audio_chunker', 'pee_stego', 'pyinstaller_utils', 'player_ui_theme', 'player_ui_icons', 'packer_ui'] + numba_hiddenimports + llvmlite_hiddenimports + cv2_hiddenimports + ffmpeg_hiddenimports

a = Analysis(
    ['src/embed_app.py'],
    pathex=['src'],
    binaries=binaries,
    datas=datas,
    hiddenimports=hiddenimports,
    hookspath=[],
    hooksconfig={},
    runtime_hooks=[],
    excludes=[],
    win_no_prefer_redirects=False,
    win_private_assemblies=False,
    cipher=block_cipher,
    noarchive=False,
)

pyz = PYZ(a.pure, a.zipped_data, cipher=block_cipher)

exe = EXE(
    pyz,
    a.scripts,
    a.binaries,
    a.zipfiles,
    a.datas,
    [],
    name='StegoPacker',
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=True,
    console=False,
    disable_windowed_traceback=False,
    argv_emulation=False,
    target_arch=None,
    codesign_identity=None,
    entitlements_file=None,
)
