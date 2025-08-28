import subprocess
import platform
import os

def open_application(app_name: str) -> str:
    """
    Opens an application based on the operating system.

    Args:
        app_name: The name of the application to open.

    Returns:
        A string indicating success or failure.
    """
    try:
        system = platform.system()
        normalized_app_name = app_name.lower()

        if system == "Windows":
            # On Windows, 'start' can find applications in the PATH
            # We add .exe for common cases like 'notepad.exe'
            if not normalized_app_name.endswith('.exe'):
                normalized_app_name += '.exe'
            subprocess.run(["start", normalized_app_name], shell=True, check=True)
        elif system == "Darwin":  # macOS
            subprocess.run(["open", "-a", app_name], check=True)
        else:  # Linux
            # Linux is case-sensitive and relies on the app being in the PATH
            subprocess.run([app_name], check=True)
        
        return f"Successfully opened {app_name}."

    except Exception as e:
        return f"Error: Could not open '{app_name}'. Reason: {e}"