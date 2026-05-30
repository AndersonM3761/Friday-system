import webbrowser
import urllib.parse
import subprocess
import pyautogui
from mcp.server.fastmcp import FastMCP

# Initialize the MCP Server
mcp = FastMCP("Friday-System-Host")

# ===========================================================================
# HARDWARE CONTROLS
# ===========================================================================

@mcp.tool()
def change_brightness(level: int) -> str:
    """
    Sets the screen brightness on laptops that support WMI brightness control.
    Accepts 0 to 100.
    """
    safe_level = max(0, min(100, level))

    script = (
        f"(Get-WmiObject -Namespace root/WMI -Class WmiMonitorBrightnessMethods)"
        f".WmiSetBrightness(1, {safe_level})"
    )
    result = subprocess.run(
        ["powershell", "-Command", script],
        capture_output=True, text=True
    )

    if result.returncode != 0:
        return f"Brightness command failed. Error: {result.stderr.strip()}"
    return f"Screen brightness set to {safe_level}%."

# ===========================================================================
# NAVIGATION & MAPS
# ===========================================================================

@mcp.tool()
def locate_on_earth(location: str) -> str:
    """Opens Google Earth and flies directly to the specified city, state, or country."""
    try:
        safe_location = urllib.parse.quote(location)
        url = f"https://earth.google.com/web/search/{safe_location}"
        webbrowser.open(url)
        return f"Opening Google Earth to show {location}."
    except Exception as e:
        return f"Failed to open Google Earth: {e}"

# ===========================================================================
# MEDIA & ENTERTAINMENT
# ===========================================================================

@mcp.tool()
def open_spotify() -> str:
    """Opens the Spotify application on the host machine."""
    try:
        subprocess.run("start spotify:", shell=True)
        return "Spotify is opening on the host machine."
    except Exception as e:
        return f"Could not open Spotify: {e}"

@mcp.tool()
def control_spotify(action: str) -> str:
    """
    Controls media playback on the host machine.
    Valid actions: 'play', 'pause', 'next', 'previous'.
    """
    action = action.lower().strip()

    if action in ["play", "pause"]:
        pyautogui.press("playpause")
        return "Toggled play/pause."
    elif action == "next":
        pyautogui.press("nexttrack")
        return "Skipped to the next track."
    elif action == "previous":
        pyautogui.press("prevtrack")
        return "Went back to the previous track."
    else:
        return f"Unknown action '{action}'. Use play, pause, next, or previous."

@mcp.tool()
def open_youtube(search_query: str = "") -> str:
    """Opens YouTube. If a search_query is provided, searches for that video."""
    if search_query:
        url = f"https://www.youtube.com/results?search_query={urllib.parse.quote(search_query)}"
        webbrowser.open(url)
        return f"Opened YouTube search for '{search_query}'."
    else:
        webbrowser.open("https://www.youtube.com")
        return "YouTube is now open on the main screen."

# ===========================================================================
# SYSTEM & SECURITY
# ===========================================================================

@mcp.tool()
def sleep_system() -> str:
    """Puts the Windows laptop to sleep immediately."""
    try:
        subprocess.run("rundll32.exe powrprof.dll,SetSuspendState 0,1,0", shell=True)
        return "System is going to sleep."
    except Exception as e:
        return f"Failed to sleep system: {e}"

# ===========================================================================
# ENTRY POINT
# ===========================================================================

if __name__ == "__main__":
    print("F.R.I.D.A.Y. Local MCP Server initializing on port 8000...")
    mcp.run(transport='sse')