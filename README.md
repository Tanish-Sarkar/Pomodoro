<div align="center">
  <img src="docs/images/banner.png" alt="Pixel-art woodland cottage glowing at dusk" width="100%">

  # Little Pomodoro

  **A small focus timer for a little more breathing room.**

  A quiet, always-on-top desktop companion with configurable focus sessions,<br>
  a simple countdown and cozy illustrated scenery.

  [Download the latest release](https://github.com/Tanish-Sarkar/Pomodoro/releases/latest) · [Explore the source](app.py) · [Report an issue](https://github.com/Tanish-Sarkar/Pomodoro/issues)

  Windows x64 · Linux x64 · macOS Apple Silicon
</div>

---

## A little space to focus

Little Pomodoro stays out of the way while you work. Keep the timer as a small draggable pill, then open its illustrated panel when you want to change modes, adjust your durations or look back at completed sessions.

<div align="center">
  <img src="docs/images/compact.png" alt="Compact focus timer with progress ring and close button" width="210">
  <p><sub>Compact view · click to expand</sub></p>
  <img src="docs/images/expanded.png" alt="Expanded Pomodoro timer with illustrated background and controls" width="510">
  <p><sub>Expanded view · click the timer or minus button to collapse</sub></p>
</div>

## Features

- **Pomodoro sessions** with separate focus and break durations and automatic switching between them.
- **Countdown mode** for a one-off timer with its own duration.
- **A compact, draggable timer** that stays on top, with a circular indicator showing time remaining.
- **Illustrated backgrounds** that rotate every minute with a smooth fade.
- **Session history** that stores up to 100 completed periods and shows the five most recent.
- **A completion bell** using the system sound when a period ends.
- **Local settings and history** stored in `.little_pomodoro.json` in your home directory.

The app has no built-in music or Spotify integration.

## Download and run

1. Open the [latest release](https://github.com/Tanish-Sarkar/Pomodoro/releases/latest) and download the package for your system.
2. Extract the archive.
3. Open the application inside.

| Platform | Download | Run |
| --- | --- | --- |
| Windows x64 | `LittlePomodoro-windows-x64.zip` | Open `LittlePomodoro.exe`. |
| macOS, Apple Silicon | `LittlePomodoro-macos-arm64.zip` | Open `LittlePomodoro.app`. |
| Linux x64 | `LittlePomodoro-linux-x64.tar.gz` | Make `LittlePomodoro` executable if needed, then run it from your desktop or terminal. |

On Linux, you can extract and launch the app with:

```bash
tar -xzf LittlePomodoro-linux-x64.tar.gz
chmod +x LittlePomodoro
./LittlePomodoro
```

The Linux build targets x86-64 and a desktop environment with X11 support. The compact window has a rectangular background on Linux and macOS.

The current downloads are unsigned. Windows SmartScreen may show an **Unknown publisher** warning, and macOS may also ask for confirmation. Only proceed if you trust the release and its source. These are portable downloads and do not require Python to be installed.

## Using the timer

### Get started

1. **Open the controls.** Click the compact timer to expand the panel. Drag the widget to move it.
2. **Choose a mode.** Select **FOCUS** for Pomodoro or **TIMER** for a one-off countdown.
3. **Start a session.** Select **START**. Use the same button to pause and **RESET** to return to the configured duration.
4. **Return to the compact view.** Click the timer in the center or the minus button in the top-right corner. Click the **×** on the compact timer to quit.

In Pomodoro mode, a completed focus period starts a break, and a completed break starts another focus period. The circular indicator shrinks as time runs out. Right-click the compact timer for quick start, pause and quit options.

### Set your durations

Click **SET** in the expanded panel. Enter whole minutes from 1 to 1,440 for focus, break and countdown, then click **SAVE SETTINGS**. Saving resets the current timer. Click **LOG** in the expanded panel to see recent completed periods.

<div align="center">
  <img src="docs/images/settings.png" alt="Settings panel for focus, break and timer durations" width="510">
  <p><sub>Settings stay inside the timer panel</sub></p>
</div>

## Run from source

The app uses Python 3.13 and Tkinter, which is included with many Python installations. On Linux, install your distribution's Tkinter package if it is missing. No third-party libraries are required to run the source.

```bash
git clone https://github.com/Tanish-Sarkar/Pomodoro.git
cd Pomodoro
python -m venv .venv
```

Activate the environment and run the app:

```powershell
# Windows PowerShell
.\.venv\Scripts\Activate.ps1
python app.py
```

```bash
# macOS or Linux
source .venv/bin/activate
python app.py
```

On Windows, `Pomodoro.bat` also opens a paused focus timer. The repository includes `pomodoro.cmd`, `podomoro.cmd` and `timer.cmd` launchers. To use `start pomodoro` or `start timer` from any Windows terminal, add the repository folder to your user PATH and open a new terminal. The command launchers start their selected countdown immediately.

## Built with

| Tool | Purpose |
| --- | --- |
| Python 3.13 | Application logic, timers and local JSON storage |
| Tkinter / Tcl-Tk | Desktop window, controls and drawing |
| PyInstaller 6.17 | Packaging standalone applications for each platform |
| GitHub Actions | Building platform-specific downloads and publishing releases |

The illustrated assets are bundled with the application. Python's standard library is sufficient at runtime when running from source. PyInstaller is a build dependency.

### Build a package

Install PyInstaller in your environment and run the build on the target operating system:

```bash
python -m pip install pyinstaller==6.17.0
python -m PyInstaller --noconfirm --clean --windowed --name LittlePomodoro --add-data "assets:assets" app.py
```

The output is placed in `dist`. The [build workflow](.github/workflows/build.yml) creates the release archives on Windows, Linux and macOS. Successful workflow runs also provide downloadable build artifacts in the Actions tab.
