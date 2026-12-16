# -*- mode: python ; coding: utf-8 -*-

import os

_EXCLUDED_MODULES = [
    "numpy",
    "tkinter",
    "unittest",
    "pydoc",
    "doctest",
    "asyncio",
    "multiprocessing",
    "email",
    "http",
    "urllib.request",
    "urllib.robotparser",
    "xml",
    "charset_normalizer",
    "PySide6.QtQml",
    "PySide6.QtQuick",
    "PySide6.QtPdf",
    "PySide6.QtNetwork",
    "PySide6.QtOpenGL",
    "PySide6.QtSql",
    "PySide6.QtTest",
    "PySide6.QtXml",
    "PySide6.QtMultimedia",
    "PySide6.QtWebEngineCore",
    "PySide6.QtWebEngineWidgets",
]

_EXCLUDED_EXACT_NAMES = {
    "opengl32sw.dll",
    "qtvirtualkeyboardplugin.dll",
    "qt6virtualkeyboard.dll",
    "qt6quick.dll",
    "qt6qml.dll",
    "qt6qmlmodels.dll",
    "qt6qmlmeta.dll",
    "qt6qmlworkerscript.dll",
    "qt6network.dll",
    "qt6opengl.dll",
    "qpdf.dll",
    "qt6pdf.dll",
    "qdirect2d.dll",
    "qtiff.dll",
    "qtuiotouchplugin.dll",
    "qoffscreen.dll",
    "qicns.dll",
    "qminimal.dll",
    "qtga.dll",
    "qwbmp.dll",
    "gm80_app.log",
}

_EXCLUDED_SUBSTRINGS = (
    "pil\\_avif",
    "pil\\_imagingcms",
    "pil\\_imagingtk",
    "__pycache__",
)


def _keep_toc_entry(entry) -> bool:
    dest = entry[0].replace("/", "\\").lower()
    base = os.path.basename(dest)
    if dest.endswith(".qm"):
        return False
    if base in _EXCLUDED_EXACT_NAMES:
        return False
    if any(sub in dest for sub in _EXCLUDED_SUBSTRINGS):
        return False
    return True


a = Analysis(
    [os.path.join(SPECPATH, "GM80Plus_Control_Center.py")],
    pathex=[SPECPATH],
    binaries=[],
    datas=[],
    hiddenimports=[],
    hookspath=[],
    hooksconfig={},
    runtime_hooks=[],
    excludes=_EXCLUDED_MODULES,
    noarchive=False,
    optimize=0,
)

a.binaries = TOC([entry for entry in a.binaries if _keep_toc_entry(entry)])
a.datas = TOC([entry for entry in a.datas if _keep_toc_entry(entry)])

pyz = PYZ(a.pure)

exe = EXE(
    pyz,
    a.scripts,
    a.binaries,
    a.datas,
    [],
    name="GM80Plus_Control_Center",
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=True,
    upx_exclude=[],
    runtime_tmpdir=None,
    console=False,
    disable_windowed_traceback=False,
    argv_emulation=False,
    target_arch=None,
    codesign_identity=None,
    entitlements_file=None,
    icon=[os.path.join(SPECPATH, "app_icon.ico")],
)
