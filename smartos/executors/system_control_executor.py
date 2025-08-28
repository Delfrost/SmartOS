import subprocess
import platform

# In file: smartos/executors/system_control_executor.py
import subprocess
import platform

def toggle_wifi(state: str) -> str:
    """
    Turns the Wi-Fi adapter on or off.
    NOTE: This requires administrator/sudo privileges to run.

    Args:
        state: The desired state, either 'on' or 'off'.

    Returns:
        A string indicating success or failure.
    """
    if state not in ['on', 'off']:
        return f"Error: Invalid state '{state}'. Please specify 'on' or 'off'."

    system = platform.system()
    action = 'enable' if state == 'on' else 'disable'
    command = []

    try:
        if system == "Windows":
            # This is the command that toggles the main Wi-Fi switch
            adapter_name = "Wi-Fi" # Ensure this matches your adapter name
            command = ["netsh", "interface", "set", "interface", f"name=\"{adapter_name}\"", f"admin={action}"]
        elif system == "Darwin":  # macOS
            command = ["networksetup", "-setairportpower", "en0", state]
        else:  # Linux
            command = ["nmcli", "radio", "wifi", state]
        
        subprocess.run(command, check=True, capture_output=True, text=True)
        return f"Successfully turned Wi-Fi {state}."

    except Exception as e:
        return f"Error: Failed to toggle WiFi. Please ensure you are running as an administrator. Details: {e}"