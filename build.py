"""
build.py — run this once to produce dist/PromoSync_Reconciler.exe
Usage:  python build.py
"""
import os
import subprocess
import sys

# Locate PyInstaller next to this Python installation
pyinstaller = os.path.join(
    os.path.dirname(sys.executable), "Scripts", "pyinstaller.exe"
)
if not os.path.exists(pyinstaller):
    # fallback — let PATH find it
    pyinstaller = "pyinstaller"

# Folders / files that must be bundled inside the .exe
added_data = [
    ("templates", "templates"),
    ("static",    "static"),
]

# Build the --add-data flags  (separator is ; on Windows, : on Mac/Linux)
sep = ";" if sys.platform == "win32" else ":"
data_flags = []
for src, dst in added_data:
    data_flags += ["--add-data", f"{src}{sep}{dst}"]

cmd = [
    pyinstaller,
    "--noconfirm",          # overwrite previous build without asking
    "--onefile",            # single .exe
    "--console",            # show console window (so user sees status)
    "--name", "PromoSync_Reconciler",
    *data_flags,
    "launcher.py",
]

print("Building PromoSync_Reconciler.exe …")
print(" ".join(cmd))
result = subprocess.run(cmd)

if result.returncode == 0:
    exe = os.path.join("dist", "PromoSync_Reconciler.exe")
    print("\nBuild complete!")
    print(f"    Executable: {os.path.abspath(exe)}")
    print("\nShare 'dist/PromoSync_Reconciler.exe' with your colleagues.")
    print("They just double-click it -- no Python required.")
else:
    print("\nBuild failed. Check the output above.")
    sys.exit(1)
