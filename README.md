# 192-211 Automated Software Testing

**Hnin Ei Ei Win** · Student ID 6705142036

This repository contains my coursework for Automated Software Testing. I used Python and pytest to check how programs handle valid inputs, invalid inputs, and edge cases. I also practiced isolating tests with mocks and running the same test with different data.

## Repository Structure

```text
st211-quizzes-6705142036/
├── week3_exercise/
├── week4_exercise/
├── week5_exercise/
├── Lab_exercise/
├── Lab6/
├── week7/
├── Lab7/
├── week8_exercise/
├── roman_conversion/
├── .gitignore
└── README.md
```

## Coursework

| Folder | Topics |
| --- | --- |
| [Week 3](week3_exercise/) | Tested bank transactions and grades, then explored how sharing an account can make tests depend on their order. |
| [Week 4](week4_exercise/) | Checked email and age validation, compared floating-point values, and tested shopping cart totals. |
| [Week 5](week5_exercise/) | Organized tests into classes and used pytest markers to group tests, skip cases, and flag expected failures. |
| [Mock exercises](Lab_exercise/) | Used mocks to return different values on successive calls and simulate exceptions. |
| [Lab 6](Lab6/) | Patched email delivery and weather readings, then verified how often failed payments were retried. |
| [Week 7](week7/) | Tested discounts and factorials with multiple inputs and gave each case a descriptive ID. |
| [Lab 7](Lab7/) | Compared access permissions for active and inactive users and wrote tests for shipping fees and free shipping. |
| [Week 8](week8_exercise/) | Loaded test cases from CSV and JSON files and used fixtures to simulate different browsers. |
| [Roman numeral conversion](roman_conversion/) | Converted Roman numerals to integers from 1 to 3999 and wrote [11 tests](roman_conversion/readme.md#running-the-tests) for valid numerals, boundary values, and invalid inputs. |

## Running the tests

With Python and pytest installed, open one folder at a time and run `python -m pytest`. This example starts in the repository root and runs Week 8.

```powershell
cd week8_exercise
python -m pytest
```

To see a separate result for each login case in [logins.csv](week8_exercise/logins.csv), run `python -m pytest -v test_csv_driven.py` from the same folder.
