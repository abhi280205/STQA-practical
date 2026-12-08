import time

from pywinauto import Application, Desktop

app = Application(backend="uia").start("notepad.exe")
desktop = Desktop(backend="uia")
deadline = time.monotonic() + 15
windows = desktop.windows(class_name="Notepad", visible_only=True)
while not windows and time.monotonic() < deadline:
    time.sleep(0.25)
    windows = desktop.windows(class_name="Notepad", visible_only=True)

if not windows:
    raise RuntimeError("Could not find a visible Notepad window.")

win = desktop.window(class_name="Notepad", found_index=len(windows) - 1)
win.set_focus()

editor = win.child_window(control_type="Document")
editor.wait("visible enabled", timeout=10)
editor.set_focus()
editor.type_keys("a" * 24 + "b" * 24 + "c" * 24)

print("Text was sent to Notepad.")
time.sleep(5)


# Linux alternative: comment out the Windows-only imports and code above,
# then uncomment this block. It uses the first installed GUI text editor.
# Install pyautogui first and run in an X11 desktop session:
# python -m pip install pyautogui
# import shutil
# import subprocess
# import pyautogui
#
# candidates = ("notepadqq", "gnome-text-editor", "gedit", "mousepad")
# editor = next(
#     (shutil.which(name) for name in candidates if shutil.which(name)),
#     None,
# )
# if editor is None:
#     raise RuntimeError("Install Notepadqq, gedit, GNOME Text Editor, or Mousepad.")
#
# subprocess.Popen([editor])
# time.sleep(2)
# pyautogui.hotkey("ctrl", "n")
# time.sleep(0.5)
# text = "a" * 24 + "b" * 24 + "c" * 24
# pyautogui.write(text, interval=0.02)