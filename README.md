# Little Pomodoro

Open a new Command Prompt or PowerShell window and run `start pomodoro` (also `start podomoro`) for a focus session, or `start timer` for a countdown. These commands start the countdown immediately. The project folder is registered in your user PATH. You can also run `Pomodoro.bat` to open a paused focus timer. The launchers use the project's Python 3.13 virtual environment in `.venv` when available, with system Python as a fallback. Tkinter is required.

The small timer starts at the bottom right. Drag it to move it, click it to open the illustrated panel, or click its X to quit. Click the timer in the center of the panel or the top-right minus to return to the small view. Right-click the small widget for start, pause and quit commands.

Use the panel controls to switch modes, start, pause and reset. SET opens settings inside the panel. Enter durations in whole minutes and click Save Settings. Saving resets the current timer. LOG shows completed sessions. Pomodoro alternates between focus and break automatically. Settings and history are stored in `.little_pomodoro.json` in your home folder. Illustrations change every minute with a short fade.

## Download the app

Open the repository's Releases page and download the package for your system. Windows includes an EXE, Linux includes a standalone executable for x86-64, and macOS includes an app for Apple Silicon. Extract the archive before opening it. On Linux, make the executable runnable with `chmod +x LittlePomodoro` if necessary. These packages are unsigned, so your operating system may ask you to confirm that you trust the app.

The build workflow also provides downloadable artifacts for each successful run under the repository's Actions tab. The Linux build targets x86-64 systems with a desktop environment and X11 support. On Linux and macOS the compact window has a rectangular background.

## Build locally

Install Python 3.13 with Tkinter and run `python -m pip install pyinstaller==6.17.0`. Run `python -m PyInstaller --noconfirm --clean --windowed --name LittlePomodoro --add-data "assets:assets" app.py`. Build separately on each target operating system. The resulting application is in `dist`.
