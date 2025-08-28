# Import the new executor functions at the top
from smartos.executors.app_executor import open_application
from smartos.executors.file_system_executor import create_file
from smartos.executors.system_control_executor import toggle_wifi

def map_task(parsed_command: dict) -> str:
    """
    Maps the parsed intent to an executable function and runs it.

    Args:
        parsed_command: The dictionary from the nlu.parse_command function.

    Returns:
        A string containing the result of the operation.
    """
    intent = parsed_command.get("intent")
    entity = parsed_command.get("entity")

    if not entity:
        return f"Error: Could not identify the target for the action '{intent}'."

    # The mapping logic now calls our executor functions
    if intent == "open_app":
        return open_application(entity)
    elif intent == "create_file":
        return create_file(entity)
    elif intent == "toggle_wifi":
        return toggle_wifi(entity)
    else:
        return "Sorry, I don't understand that command."