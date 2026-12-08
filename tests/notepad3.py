import time

from pywinauto import Application, Desktop

Application(backend="uia").start("notepad.exe")

desktop = Desktop(backend="uia")
deadline = time.monotonic() + 15
windows = desktop.windows(class_name="Notepad", visible_only=True)
while not windows and time.monotonic() < deadline:
    time.sleep(0.5)
    windows = desktop.windows(class_name="Notepad", visible_only=True)

if not windows:
    raise RuntimeError("Could not find a visible Notepad window.")

notepad = desktop.window(
    class_name="Notepad",
    found_index=len(windows) - 1,
)
notepad.set_focus()
notepad.type_keys("^n", pause=0.1)
time.sleep(1)

editor = notepad.child_window(control_type="Document")
if not editor.exists(timeout=2):
    editor = notepad.child_window(control_type="Edit")

editor.wait("visible enabled", timeout=10)
editor.set_focus()
editor.type_keys("^b")
text = "The Text is Bold"
editor.type_keys(text, with_spaces=True, pause=0.05)
editor.type_keys("^b")

if text not in editor.window_text():
    raise RuntimeError("Notepad did not receive the complete text.")


# Linux Notepadqq alternative:
# Comment out the Windows-only imports and code above, then uncomment this block.
# Install Notepadqq and run in an X11 desktop session:
# python -m pip install pyautogui
# import shutil
# import subprocess
# import pyautogui
#
# notepadqq = shutil.which("notepadqq")
# if notepadqq is None:
#     raise RuntimeError("Notepadqq is not installed or not on PATH.")
#
# subprocess.Popen([notepadqq])
# time.sleep(2)
# pyautogui.hotkey("ctrl", "n")
# time.sleep(0.5)
# pyautogui.write("The Text is Bold", interval=0.05)