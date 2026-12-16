# Aigo GM80 Plus Control Center

A standalone Windows desktop utility (`PySide6`) for direct hardware control of the **Aigo GM80 Plus** wireless/wired gaming mouse (YJX-CHIP / PAW3311) over USB HID (`MI_02`, `UsagePage=0xFF01`, `Usage=0x0010`), featuring a glassmorphic Arabic/English UI, a low-RAM tray-first architecture, and a lean **~27.9 MB** standalone `.exe`.

## Key Features

### Direct Hardware Control (`2.4G Dongle VID_A8A5/PID_2255` & `USB-C Wired VID_A8A4/PID_2255`)
- **6 Fixed DPI Stages:** `800`, `1200`, `1600`, `3200`, `5000`, and `12000 DPI` with customizable LED indicator colors.
- **Hardware DPI Button Sync:** Non-blocking background HID listener thread that detects physical bottom DPI button presses (`AA FA`, `AA 22`, `AA 0E`) and syncs immediately with the UI, tray tooltip, and `settings.json`.
- **Polling Rate & Debounce:** Switch between `125 / 250 / 500 / 1000 Hz` and adjust click debounce time with onboard flash verification.
- **Full Button Remapping & Raw Input Interactive Preview:**
  - Remap mouse buttons with onboard flash memory persistence (`CMD 0x08` / `CMD 0x09`).
  - **Windows Raw Input Interactive Preview:** Passively observes `WM_INPUT` (Keyboard + HID Consumer Control), `WM_APPCOMMAND`, and `WM_KEYDOWN` while the **Buttons** tab is active so physical clicks of remapped **media/volume** (`Volume Up/Down/Mute`, `Play/Pause`, `Next/Previous Track`, `Stop`, `Calculator`) and **keyboard** buttons highlight live on the interactive mouse diagram without blocking OS actions.
- **Advanced Sensor, LOD & Performance Settings (`CMD 0x0E` / `CMD 0x0F`):**
  - **Lift-Off Distance (`LOD`):** Hardware unlock for `1.0mm` / `2.0mm` liftoff height (`TX[50]` / `RX[49]`) persisted and read back via `0x0E`/`0x0F` HID packets.
  - **E-Sports High-Performance Mode:** Hardware unlock toggling between `Normal` (`1`) and `E-Sports` (`2`) (`TX[54]` / `RX[53]`) via `0x0E`/`0x0F` HID packets for maximum sensor responsiveness.
  - **Motion Sync** (`0x20`, enabled by default), **Angle Snap** (`0x01`), **Ripple Control** (`0x10`), and **Scroll Direction** (`Forward` / `Reverse`).
  - **Restore Factory Settings:** Reset all onboard mouse settings (DPI, buttons, polling rate, debounce, LOD, E-Sports mode, and sensor flags) back to factory defaults with confirmation dialog.
- **Clean Connection Status UI:**
  - Displays accurate live connection badges in the header and tray (`Connected (2.4G)`, `Connected (USB-C) • Charging`, `Wired + 2.4G • USB-C`, `Sleep`, `Bluetooth` read-only mode, or `Disconnected`).
  - Removed placeholder/fake 2.4G & wired battery percentages and redundant battery header/alert UI settings; real battery percentage reporting remains active for Bluetooth connections when provided by Windows.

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
- **True Lazy `MainWindow`:** The main window is not instantiated when starting in tray mode and is destroyed (`deleteLater()`) upon hiding/closing to tray while the lightweight `AppTrayHost` keeps tray status, DPI sync, and Game Profiles running.
- **64-bit `EmptyWorkingSet` RAM Trimming:** Safe 64-bit `ctypes` working-set trimming (`EmptyWorkingSet` / `SetProcessWorkingSetSize`) on startup in tray, window hide/destroy, and periodic idle intervals.
- **Lazy Prescaled Wallpapers:** Only the active wallpaper is loaded, prescaled via `QImageReader.setScaledSize()` to window dimensions, and unloaded immediately when hidden.

### Interface & Customization
- **Bilingual UI (Arabic RTL / English LTR):** Instant live language switching located in **Settings -> General -> App Language** (`العربية / English`), saved automatically to `settings.json`.
- **Appearance & Themes:** Dark, Light, and System themes with custom accent color picker, optional window wallpapers (dim/blur/panel opacity), and custom app/tray/shortcut icons.

## Quick Start (Standalone Executable)
Download **`GM80Plus_Control_Center.exe`** (~27.9 MB) directly from the repository root or the latest [GitHub Release](https://github.com/legard20/Aigo-GM80-Plus-Control/releases/latest) — no Python installation required.

## Requirements (From Source)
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

## Rebuild Lean Standalone EXE (~27.9 MB)
Contributors who customize `GM80Plus_Control_Center.py` can rebuild the lean single-file executable in one command using the included spec file (`GM80Plus_Control_Center.spec`), which strips unused Qt modules/DLLs, `.qm` translation files, and optional Pillow plugins with UPX compression:
```bash
pyinstaller GM80Plus_Control_Center.spec
```
The compiled executable will be written to `dist\GM80Plus_Control_Center.exe`.
