from pywinauto import Application, Desktop

import time

Application(backend="uia").start("notepad.exe")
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
editor.type_keys("Hello Automation!", with_spaces=True)
editor.type_keys("^s")

save = desktop.window(title_re="(?i).*save as.*", process=win.process_id())
save.wait("visible enabled", timeout=10)
file_name = save.child_window(title="File name:", control_type="Edit")
file_name.wait("visible enabled", timeout=10)
file_name.set_edit_text("Test.txt")
save.child_window(title="Save", control_type="Button").click()
time.sleep(2)
win.close()


# Linux alternative: comment out the Windows-only imports and code above,
# then uncomment this block. It uses the first installed GUI text editor.
# Install pyautogui first and run in an X11 desktop session:
# python -m pip install pyautogui
# import shutil
# import subprocess
# import time
# from pathlib import Path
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
# output = Path("Test.txt").resolve()
# if output.exists():
#     raise FileExistsError(f"Refusing to overwrite existing file: {output}")
# output.touch()
#
# proc = subprocess.Popen([editor, str(output)])
# time.sleep(2)
# if proc.poll() not in (None, 0):
#     raise RuntimeError(f"{editor} exited early with code {proc.returncode}.")
#
# pyautogui.write("Hello Automation!", interval=0.05)
# pyautogui.hotkey("ctrl", "s")
# time.sleep(2)
# pyautogui.hotkey("ctrl", "q")
# if proc.poll() is None:
#     try:
#         proc.wait(timeout=3)
#     except subprocess.TimeoutExpired:
#         proc.terminate()