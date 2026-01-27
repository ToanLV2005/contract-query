from name_matching.name_match import name_match  
from datetime import datetime


def parse_test_file(filepath: str) -> list:
    """
    Parse test file and return list of (query, expected_name) tuples.
    Skips comment lines (starting with #) and empty lines.
    """
    test_cases = []

    with open(filepath, 'r', encoding='utf-8') as f:
        lines = f.readlines()

    i = 0
    while i < len(lines):
        line = lines[i].strip()

        # Skip comments and empty lines
        if not line or line.startswith('#'):
            i += 1
            continue

        # Parse Query line
        if line.startswith('Query:'):
            query = line[6:].strip()

            # Next non-empty line should be Name
            i += 1
            while i < len(lines) and not lines[i].strip():
                i += 1

            if i < len(lines) and lines[i].strip().startswith('Name:'):
                expected = lines[i].strip()[5:].strip()
                test_cases.append((query, expected))

        i += 1

    return test_cases


def format_output(result):
    """Format the full output for display."""
    if result is None:
        return "None"

    lines = []
    lines.append(f"  Extracted: {result.get('Extracted name')}")
    retrieved = result.get('Retrieved names', [])
    lines.append(f"  Retrieved: {len(retrieved)} candidates")
    lines.append(f"  Fuzzy matched: {result.get('Matched names')}")
    lines.append(f"  Final result: {result.get('result')}")
    return "\n".join(lines)


def run_tests(test_file: str, output_file: str):
    """Run all test cases and write results to output file."""
    test_cases = parse_test_file(test_file)

    correct = 0
    total = len(test_cases)
    results = []

    print(f"Running {total} tests...\n")

    for idx, (query, expected) in enumerate(test_cases):
        print(f"[{idx+1}/{total}] Testing: {query}")

        try:
            result = name_match(query)
            output_name = result["result"]
            error = None
        except Exception as e:
            result = None
            output_name = None
            error = str(e)

        # Check correctness
        if expected == "NONE":
            is_correct = output_name is None or output_name == "NONE"
        else:
            is_correct = output_name == expected

        if is_correct:
            correct += 1
            status = "PASS"
        else:
            status = "FAIL"

        results.append({
            "query": query,
            "output": result,
            "output_name": output_name,
            "expected": expected,
            "status": status,
            "error": error
        })

    # Write results to file
    with open(output_file, 'w', encoding='utf-8') as f:
        f.write(f"Test Run: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
        f.write(f"Total Tests: {total}\n")
        f.write("=" * 70 + "\n\n")

        for r in results:
            f.write("=" * 70 + "\n")
            f.write(f"Query: {r['query']}\n")
            f.write(f"Output:\n{format_output(r['output'])}\n")
            f.write(f"Expected: {r['expected']}\n")
            if r['error']:
                f.write(f"Error: {r['error']}\n")
            f.write(f"Status: {r['status']}\n")

        f.write("=" * 70 + "\n\n")
        f.write("=" * 70 + "\n")
        f.write("SUMMARY\n")
        f.write("=" * 70 + "\n")
        f.write(f"Correct: {correct}/{total}\n")
        f.write(f"Accuracy: {(correct/total)*100:.2f}%\n")

    # Also print summary to console
    print(f"\n{'='*50}")
    print(f"Test completed: {correct}/{total} ({(correct/total)*100:.2f}%)")
    print(f"Results written to: {output_file}")


if __name__ == "__main__":
    run_tests(
        test_file="test/name_matching_test.txt",
        output_file="test/test_results.txt"
    )
