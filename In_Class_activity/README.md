# Monday VU – In-Class Activity

## Student Information

- **Name** – Kaung Myat Tun
- **Student ID** – 6705140059


Python and pytest exercises covering software testing, assertions, fixtures, parametrization, mocking, and input validation.

## Requirements

- Python 3
- pytest

## Setup

From the `In_Class_activity` directory, create a virtual environment.

```bash
python -m venv .venv
```

Activate it using your operating system.

**macOS / Linux**

```bash
source .venv/bin/activate
```

**Windows PowerShell**

```powershell
.venv\Scripts\Activate.ps1
```

Install pytest.

```bash
python -m pip install pytest
```

## Running Tests

Run an individual activity from the `In_Class_activity` directory.

```bash
python -m pytest Assertions
python -m pytest Bank
python -m pytest Grade
python -m pytest "Positive&Negative"
python -m pytest Roman
python -m pytest Marker
python -m pytest Mock
python -m pytest fixture-lab
python -m pytest weather
```

For the parameterization lab, change into its directory because some tests load local CSV and JSON files.

```bash
cd param-lab
python -m pytest
```

Some exercises contain incomplete or intentionally failing examples.

### Useful pytest Commands

```bash
python -m pytest -v
python -m pytest -q
python -m pytest --collect-only
python -m pytest -k "name"
```

## Activities

### Assertions

Demonstrates basic assertions and floating-point comparisons.

- `test_collections.py` — list, dictionary, and set comparisons.
- `test_floats.py` — approximate floating-point comparisons using `pytest.approx`.

### Bank

Demonstrates testing a bank account class.

- `bank.py` — account balance, deposits, and withdrawals.
- `test_bank.py` — basic account testing.
- `test_dependent.py` — tests using shared state.
- `test_independent.py` — tests with independently created state.

### Grade

Converts numeric scores into letter grades.

- `grade.py` — implements `letter_grade(score)`.
- `test_grade.py` — tests grade boundaries and invalid scores.

| Score | Grade |
| --- | --- |
| 80–100 | A |
| 70–79 | B |
| 60–69 | C |
| 0–59 | F |

### Positive&Negative

Demonstrates positive, negative, and boundary-value testing.

- `validators.py` — email format and age validation.
- `test_positivevalidators.py` — accepted inputs.
- `test_negativevalidators.py` — rejected inputs and expected exceptions.

### Roman

Converts between Roman numerals and integers.

- `roman.py` — conversion and Roman numeral validation.
- `test_roman.py` — valid numerals, lowercase inputs, invalid formats, and boundary cases.

Run the interactive converter with

```bash
python Roman/roman.py
```

### Marker

Demonstrates pytest markers and test execution controls.

- `test_markers.py` — custom markers such as `smoke`, `slow`, and `regression`.
- `test_skips.py` — unconditional and conditional skipping.
- `test_conditional.py` — environment-dependent test execution.
- `test_xfail.py` — expected failures and unexpected passes.
- `test_strict.py` — undeclared marker example.
- `pytest.ini` — pytest configuration and marker registration.

Run tests with a particular marker from the `Marker` directory.

```bash
python -m pytest -m smoke
python -m pytest -m regression
```

### Mock

Introduces mocking with Python's `unittest.mock`.

- `payment.py` — payment gateway and order processing example.
- `test_mock_basics.py` — mock objects, attributes, and return values.
- `Lab_Mock/` — exercises covering return values and side effects.

### fixture-lab

Demonstrates reusable pytest fixtures.

- `bank.py` — bank account implementation.
- `test_after.py` — account fixture used by deposit and withdrawal tests.

### param-lab

Demonstrates parameterized and data-driven testing.

- `discount.py` — discount calculation.
- `mathutils.py` — even-number checks and factorial calculations.
- `validate.py` — basic input validation example.
- `test_param.py` — parameterized tests.
- `test_multi.py` — combinations of multiple parameters.
- `test_factorial.py` — factorial test cases.
- `test_discount.py` — discount calculations.
- `test_discount_error.py` — invalid discount percentages.
- `test_default_ids.py` — automatically generated test IDs.
- `test_param_ids.py` — custom test IDs.
- `test_param_marks.py` — marks applied to individual cases.
- `test_browser.py` — parameterized fixture with setup and teardown.
- `test_parm_fixture.py` — fixture parametrization exercise.
- `test_csv_driven.py` — CSV-based test data.
- `test_dat_driven.py` — JSON-based test data.
- `logins.csv` — sample CSV test data.
- `test_cases.json` — sample JSON test data.

### weather

Demonstrates patching a function to produce predictable test results.

- `weather.py` — temperature generation and weather descriptions.
- `test_solution_previw.py` — tests using `unittest.mock.patch`.

## Project Structure

```text
Monday_VU/
├── In_Class_activity/
│   ├── Assertions/
│   ├── Bank/
│   ├── Grade/
│   ├── Marker/
│   ├── Mock/
│   │   └── Lab_Mock/
│   ├── Positive&Negative/
│   ├── Roman/
│   ├── fixture-lab/
│   ├── param-lab/
│   ├── weather/
│   └── README.md
└── venv/
```

## Notes

- Run activities separately when possible.
- The repository includes virtual environment directories. Avoid collecting tests from those directories.
- Some lab exercises contain incomplete code, intentional failures, or inconsistent test data.
- The `param-lab` CSV header uses `vaild`, while its loader expects `valid`.
- `test_parm_fixture.py` contains a misspelled fixture decorator.
- Some files under `Mock/Lab_Mock` contain unfinished examples that may prevent test collection.
- A successful test run for every activity has not been verified.