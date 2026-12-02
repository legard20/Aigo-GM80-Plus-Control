# Aigo GM80 Plus Control Center

A standalone Windows desktop utility (`PySide6`) for direct hardware control of the **Aigo GM80 Plus** wireless/wired gaming mouse (YJX-CHIP / PAW3311) over USB HID (`MI_02`, `UsagePage=0xFF01`, `Usage=0x0010`), featuring a glassmorphic Arabic/English UI and a low-RAM tray-first architecture.

## Key Features

### Direct Hardware Control (`2.4G Dongle VID_A8A5/PID_2255` & `USB-C Wired VID_A8A4/PID_2255`)
- **6 Fixed DPI Stages:** `800`, `1200`, `1600`, `3200`, `5000`, and `12000 DPI` with customizable LED indicator colors.
- **Hardware DPI Button Sync:** Non-blocking background HID listener thread that detects physical bottom DPI button presses (`AA FA`, `AA 22`, `AA 0E`) and syncs immediately with the UI, tray tooltip, and `settings.json`.
- **Polling Rate & Debounce:** Switch between `125 / 250 / 500 / 1000 Hz` and adjust click debounce time with onboard flash verification.
- **Full Button Remapping:** Remap mouse buttons with live visual feedback and onboard memory persistence.
- **Advanced Sensor & Movement Settings (`CMD 0x0F` / `CMD 0x0E`):**
  - **Motion Sync** (`0x20`, enabled by default)
  - **Angle Snap** (`0x01`, disabled by default)
  - **Ripple Control** (`0x10`, disabled by default)
  - **Scroll Direction** (`Forward` / `Reverse`)
  - **Restore Factory Settings:** Reset all onboard mouse settings (DPI, buttons, polling rate, debounce, and sensor flags) back to factory defaults with confirmation dialog.
- **Live Battery Telemetry (`CMD 0x30`):** Real-time battery percentage, charging detection over USB-C wired connection, customizable header and system tray battery indicators, and low-battery alerts.

### Windows System Mouse Settings
- Dedicated **Windows Mouse** tab inside **Settings** using native `user32` Win32 APIs (`SystemParametersInfoW` and `GetDoubleClickTime` / `SetDoubleClickTime`) without sending any HID packets:
  - Pointer movement speed (`1–20`)
  - Enhance Pointer Precision toggle
  - Wheel scroll speed (`1–10` lines or **One Screen at a Time**)
  - Double-click speed (`200–900 ms`)
  - Reads live OS values every time Settings opens.

### Game Profiles
- Automatic per-game DPI stage and polling rate switching when a configured game window comes to the foreground.
- Live hardware readback verification, automatic retry when the HID write channel is busy, and configurable exit countdown before reverting to the default profile.

### Silent Tray Startup & Low-RAM Architecture
- **Silent Tray Startup:**
  - **Start with Windows** (`HKCU\Software\Microsoft\Windows\CurrentVersion\Run` with `--tray` and automatic registry migration).
  - **Start minimized in tray** (`start_minimized_in_tray`, enabled by default) keeps startup completely silent in the system tray.
- **True Lazy `MainWindow`:** The main window is not instantiated when starting in tray mode and is destroyed (`deleteLater()`) upon hiding/closing to tray while the lightweight `AppTrayHost` keeps tray telemetry, DPI sync, and Game Profiles running.
- **64-bit `EmptyWorkingSet` RAM Trimming:** Safe 64-bit `ctypes` working-set trimming (`EmptyWorkingSet` / `SetProcessWorkingSetSize`) on startup in tray, window hide/destroy, and periodic idle intervals.
- **Lazy Prescaled Wallpapers:** Only the active wallpaper is loaded, prescaled via `QImageReader.setScaledSize()` to window dimensions, and unloaded immediately when hidden.

### Interface & Customization
- **Bilingual UI (Arabic RTL / English LTR):** Instant live language switching located in **Settings -> General -> App Language** (`العربية / English`), saved automatically to `settings.json`.
- **Appearance & Themes:** Dark, Light, and System themes with custom accent color picker, optional window wallpapers (dim/blur/panel opacity), and custom app/tray/shortcut icons.

## Requirements
```bash
pip install -r requirements.txt
```

## Run from Source
```bash
python GM80Plus_Control_Center.py
```

For silent tray startup:
```bash
python GM80Plus_Control_Center.py --tray
```

## Build Lean Standalone EXE
```bash
pyinstaller --noconfirm --onefile --windowed --icon=app_icon.ico --exclude-module PySide6.QtNetwork --exclude-module PySide6.QtQml --exclude-module PySide6.QtQuick --exclude-module PySide6.QtSql --exclude-module PySide6.QtTest --exclude-module PySide6.QtXml --exclude-module PySide6.QtOpenGL --exclude-module PySide6.QtMultimedia --exclude-module PySide6.QtPdf --exclude-module PySide6.QtWebEngineCore --exclude-module PySide6.QtWebEngineWidgets --exclude-module tkinter --exclude-module unittest --exclude-module pydoc --name "GM80Plus_Control_Center" GM80Plus_Control_Center.py
```
