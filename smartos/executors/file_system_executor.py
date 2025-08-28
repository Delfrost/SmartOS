import os

def create_file(file_name: str) -> str:
    """
    Creates a new, empty file on the desktop.

    Args:
        file_name: The name of the file to create.

    Returns:
        A string indicating success or failure.
    """
    try:
        # Get the path to the user's desktop
        desktop_path = os.path.join(os.path.join(os.environ['USERPROFILE']), 'Desktop') 
        file_path = os.path.join(desktop_path, file_name)

        if os.path.exists(file_path):
            return f"Error: File '{file_name}' already exists on your Desktop."
        else:
            # Create the file
            with open(file_path, 'w') as f:
                pass  # Just create an empty file
            return f"Successfully created '{file_name}' on your Desktop."

    except Exception as e:
        return f"Error: Could not create file. Reason: {e}"