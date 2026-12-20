"""Python reference model for the SWYNEX digital logic controller."""

def controller(reset, enable, input_a, input_b):
    """Return the output for valid binary inputs; raise ValueError otherwise."""
    inputs = {
        "reset": reset,
        "enable": enable,
        "input_a": input_a,
        "input_b": input_b,
    }

    for name, value in inputs.items():
        if value is None:
            raise ValueError(f"Missing {name}")

    for name, value in inputs.items():
        if type(value) is not int or value not in (0, 1):
            raise ValueError(f"Invalid {name}: expected 0 or 1")

    return int((not reset) and enable and input_a and input_b)


if __name__ == "__main__":
    import csv
    from pathlib import Path

    data_file = Path(__file__).resolve().parents[1] / "working" / "practice-data.csv"
    passed = 0
    total = 0

    print("SWYNEX Digital Logic Controller - Python validation")
    with data_file.open(newline="", encoding="utf-8") as file:
        for row in csv.DictReader(file):
            total += 1
            values = [int(row[key]) for key in ("reset", "enable", "input_a", "input_b")]
            expected = int(row["expected_output"])
            observed = controller(*values)
            status = "PASS" if observed == expected else "FAIL"
            passed += status == "PASS"
            print(f'{row["case_id"]}: expected={expected}, observed={observed} -> {status}')

    print(f"Summary: {passed}/{total} cases passed")

    for label, values in [
        ("T02 missing input", (0, 1, 1, None)),
        ("T03 invalid input", (0, 1, 2, 1)),
    ]:
        try:
            controller(*values)
        except ValueError as error:
            print(f"{label}: ERROR: {error}")
