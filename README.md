# Text Finder (Windows)

A small offline desktop program that searches your own `data/text.txt` file as you type.

## Features
- Search updates automatically while typing.
- Case-insensitive substring matching.
- Supports UTF-8 text, including Turkmen, Russian and English characters.
- On-screen virtual keyboard, Backspace, Space and Clear.
- Scrollable results with matching text highlighted.
- No internet connection or GPU required.

## Run from Python
1. Install Python 3.11 or newer.
2. Open PowerShell in this folder.
3. Run `py main.py`.

Tkinter is included with most standard Windows Python installations.

## Build finder.exe
1. Open this folder on Windows.
2. Double-click `build.bat`.
3. When it finishes, the executable will be in `dist\finder.exe`.

The build script uses PyInstaller. Internet is needed only to install PyInstaller the first time.
For portable use, keep `finder.exe` and the `data` folder together. Put your own text in
`data\text.txt`, using UTF-8 encoding and preferably one sentence per line.

## Usage
- Type in the search box or click the virtual keyboard.
- Results refresh automatically.
- Use the scrollbar to browse multiple matches.
- Close (X) exits the application. It does not install a global keyboard hook or run invisibly.
- This app searches only its own text file; it does not read browser pages or interact with SEB.

## Notes
This ZIP contains the complete Python source project and Windows build script. The EXE is
built on the target Windows computer by running `build.bat`.
