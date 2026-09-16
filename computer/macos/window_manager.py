import subprocess
from typing import List, Optional
from ..core.models import Window, WindowState, Screen

class MacOSWindowManager:
    """macOS Window Manager using AppleScript (osascript) and System Events."""

    def list_windows(self, include_hidden: bool = False) -> List[Window]:
        windows: List[Window] = []
        script = '''
        tell application "System Events"
            set winList to {}
            repeat with p in (every process whose background only is false)
                set pName to name of p
                repeat with w in (every window of p)
                    set wName to name of w
                    set wPos to position of w
                    set wSize to size of w
                    set end of winList to (pName & "|||" & wName & "|||" & (item 1 of wPos) & "|||" & (item 2 of wPos) & "|||" & (item 1 of wSize) & "|||" & (item 2 of wSize))
                end repeat
            end repeat
            return winList
        end tell
        '''
        try:
            res = subprocess.run(["osascript", "-e", script], capture_output=True, text=True, timeout=5)
            if res.returncode == 0 and res.stdout.strip():
                lines = res.stdout.strip().split(", ")
                for i, line in enumerate(lines):
                    parts = line.split("|||")
                    if len(parts) == 6:
                        app_name = parts[0]
                        title = parts[1]
                        x = int(parts[2]) if parts[2].isdigit() else 0
                        y = int(parts[3]) if parts[3].isdigit() else 0
                        w = int(parts[4]) if parts[4].isdigit() else 0
                        h = int(parts[5]) if parts[5].isdigit() else 0

                        if not include_hidden and (w <= 0 or h <= 0):
                            continue

                        windows.append(Window(
                            id=f"mac_win_{i+1}",
                            title=title,
                            app_name=app_name,
                            is_active=False,
                            state=WindowState.NORMAL,
                            bounds={"x": x, "y": y, "width": w, "height": h},
                            process_id=None
                        ))
        except Exception:
            pass
        return windows

