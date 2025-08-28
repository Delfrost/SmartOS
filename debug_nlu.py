# File: debug_nlu.py
from smartos.core.nlu import parse_command

# The exact command that is failing from your test case
failing_command = "write a document named project_plan.txt"

print("--- Debugging the NLU function ---")
print(f"Input Command: '{failing_command}'")
print("-" * 35)

# Call the function directly and capture the output
parsed_result = parse_command(failing_command)

print("Actual Output from parse_command:")
print(parsed_result)
print("-" * 35)

# Check the values
intent = parsed_result.get('intent')
entity = parsed_result.get('entity')

print("Verification:")
print(f"Intent Identified: '{intent}' (Expected: 'create_file')")
print(f"Entity Identified: '{entity}' (Expected: 'project_plan.txt')")