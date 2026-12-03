
import pandas as pd
import clean_expenses as app
import tempfile
from pathlib import Path
from contextlib import redirect_stdout
from io import StringIO

test_results = []


def run_test(case_id, description, data, expected):
    with tempfile.TemporaryDirectory() as temp:
        folder = Path(temp)

        # Create independent test input
        input_file = folder / "input.csv"
        data.to_csv(input_file, index=False)

        # Redirect program outputs to temporary folder
        app.INPUT_FILE = input_file
        app.OUTPUT_FILE = folder / "clean.csv"
        app.CHART_FILE = folder / "chart.png"

        output = StringIO()

        try:
            with redirect_stdout(output):
                app.clean_expenses()

            actual_output = output.getvalue()

            if case_id == "TC01":
                cleaned = pd.read_csv(app.OUTPUT_FILE)
                passed = (
                    len(cleaned) == 11
                    and cleaned["transaction_id"].is_unique
                    and cleaned["amount"].notna().all()
                    and cleaned["amount"].sum() == 4000
                )
                actual = "11 rows, no duplicates, no missing values, total Rs. 4000"

            elif case_id == "TC04":
                cleaned = pd.read_csv(app.OUTPUT_FILE)
                passed = (
                    "WARNING: Unexpected categories found:" in actual_output
                    and "Unexpected" in cleaned["category"].values
                )
                actual = "Unexpected category retained with warning"

            else:
                passed = False
                actual = "Unexpected successful execution"

        except ValueError as error:
            actual = str(error)
            passed = expected.lower() in actual.lower()

        test_results.append({
            "case_id": case_id,
            "input": description,
            "expected_behavior": expected,
            "actual_behavior": actual,
            "result": "PASS" if passed else "FAIL"
        })


# Test 1: Normal dataset
normal_data = pd.read_csv("expenses.csv")
run_test(
    "TC01",
    "Original expense dataset",
    normal_data,
    "11 cleaned rows, total Rs. 4000"
)

# Test 2: Empty table
empty_data = pd.DataFrame(
    columns=["transaction_id", "category", "amount"]
)
run_test(
    "TC02",
    "CSV with headers but no transaction rows",
    empty_data,
    "expense table is empty"
)

# Test 3: All amounts missing
missing_data = pd.DataFrame({
    "transaction_id": ["M001", "M002"],
    "category": ["Food", "Travel"],
    "amount": [None, None]
})
run_test(
    "TC03",
    "All transaction amounts missing",
    missing_data,
    "All expense amounts are missing"
)

# Test 4: Unexpected category
unexpected_data = pd.DataFrame({
    "transaction_id": ["U001", "U002"],
    "category": ["Food", "Unexpected"],
    "amount": [100, 50]
})
run_test(
    "TC04",
    "Dataset contains an unexpected category",
    unexpected_data,
    "Unexpected category retained with warning"
)

# Restore original file paths
app.INPUT_FILE = app.BASE_DIR / "expense_data.csv"
app.OUTPUT_FILE = app.BASE_DIR / "clean.csv"
app.CHART_FILE = app.BASE_DIR / "category_totals.png"

# Save actual test report
report = pd.DataFrame(test_results)
report.to_csv("test_report.csv", index=False)

print("\nINDEPENDENT TEST REPORT")
print(report.to_string(index=False))
print("\nReport saved as test_report.csv")
