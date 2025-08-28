import json
import time
import pandas as pd
from smartos.core.nlu import parse_command
import os

def run_evaluation():
    """
    Runs the evaluation suite for the NLU module.
    It checks accuracy, measures latency, and logs results.
    """
    # Load the test cases
    with open('tests/test_cases.json', 'r') as f:
        test_cases = json.load(f)

    results = []
    correct_predictions = 0

    print("--- Starting NLU Evaluation ---")

    for i, test in enumerate(test_cases):
        command = test["command"]
        
        # Measure latency
        start_time = time.time()
        parsed_result = parse_command(command)
        end_time = time.time()
        
        latency = (end_time - start_time) * 1000  # in milliseconds

        # Check accuracy
        intent_correct = parsed_result["intent"] == test["expected_intent"]
        entity_correct = parsed_result["entity"] == test["expected_entity"]
        is_correct = intent_correct and entity_correct
        
        if is_correct:
            correct_predictions += 1
            status = "PASS"
        else:
            status = "FAIL"

        results.append({
            "Test Name": f"Test {i+1} ({test['tier']})",
            "Description": command,
            "Status": status,
            "Latency (ms)": f"{latency:.2f}",
            "Actual Intent": parsed_result["intent"],
            "Expected Intent": test["expected_intent"],
            "Actual Entity": parsed_result["entity"],
            "Expected Entity": test["expected_entity"],
        })
        print(f"Test {i+1}/{len(test_cases)}: {status}")

    # --- Generate Reports ---
    output_dir = 'output'
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)

    # Convert results to a pandas DataFrame for easy export
    df = pd.DataFrame(results)

    # Save results to JSON and Excel
    df.to_json(os.path.join(output_dir, 'evaluation_results.json'), orient='records', indent=4)
    df.to_excel(os.path.join(output_dir, 'evaluation_results.xlsx'), index=False)
    
    # --- Print Summary ---
    accuracy = (correct_predictions / len(test_cases)) * 100
    avg_latency = df["Latency (ms)"].astype(float).mean()

    print("\n--- Evaluation Complete ---")
    print(f"Overall Accuracy: {accuracy:.2f}%")
    print(f"Average Latency: {avg_latency:.2f} ms")
    print(f"Results saved to '{output_dir}/evaluation_results.json' and '{output_dir}/evaluation_results.xlsx'")

if __name__ == "__main__":
    run_evaluation()