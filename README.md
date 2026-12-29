# 192-211 Automated Software Testing

**Hnin Ei Ei Win** · Student ID 6705142036

This repository contains my coursework for Automated Software Testing. I used Python and pytest to check how programs handle valid inputs, invalid inputs, and edge cases. I also practiced isolating tests with mocks and running the same test with different data.

## Repository Structure

```text
st211-quizzes-6705142036/
├── week3_exercise/                     # Test design and independence
│   ├── bank.py                         # Deposits, withdrawals and balances
│   ├── grades.py                       # Score to letter grade conversion
│   ├── test_bank.py                    # Bank account operations
│   ├── test_dependency.py              # Tests sharing a single account
│   ├── test_grades.py                  # Grade boundaries
│   ├── test_independent.py             # Fresh account for each test
│   └── test_names.py                   # Descriptive test names for bank operations
│
├── week4_exercise/                     # Assertions and validation
│   ├── README.md                       # Week 4 guide
│   ├── shopping.py                     # Shopping cart operations
│   ├── test_collections.py             # List, dictionary and set comparisons
│   ├── test_floats.py                  # Floating-point comparisons
│   ├── test_negative.py                # Invalid emails and ages
│   ├── test_positive.py                # Valid emails and ages
│   ├── test_shopping.py                # Item counts and cart totals
│   └── validators.py                   # Email and age validation rules
│
├── week5_exercise/                     # Test organization and markers
│   ├── README.md                       # Week 5 guide
│   ├── pytest.ini                      # Test discovery and strict marker settings
│   ├── shopping.py                     # Shopping cart implementation
│   ├── test_collections.py             # Collection assertions
│   ├── test_conditional.py             # Skip when /etc/hosts is missing
│   ├── test_floats.py                  # Approximate equality with pytest.approx
│   ├── test_makers.py                  # Smoke, slow and regression markers
│   ├── test_shopping.py                # Cart tests grouped in a class
│   ├── test_skips.py                   # Unconditional and version-based skips
│   ├── test_strict.py                  # Unregistered marker example
│   └── test_xfail.py                   # Expected failures and unexpected passes
│
├── Lab_exercise/                       # Mock return values and side effects
│   ├── test_comparison.py              # Uppercase conversion through a mock
│   ├── test_mock_basics.py             # Basic mock behavior
│   ├── test_return_value.py            # Fixed return value
│   ├── test_side_effect_exception.py   # Simulated login exception
│   ├── test_side_effect_function.py    # Double an input with a callback
│   └── test_side_effect_list.py        # Different responses on successive calls
│
├── Lab6/                               # Mocking and patching dependencies
│   ├── date_utils.py                   # Report names based on the year
│   ├── notifications.py                # Welcome email delivery
│   ├── payment.py                      # Payment gateway and order processing
│   ├── retry.py                        # Retry logic for failed charges
│   ├── test_date_utils.py              # Report name with a patched year
│   ├── test_mock_basics.py             # Mock calls, attributes and return values
│   ├── test_mock_exceptions.py         # Payment gateway failure
│   ├── test_mock_time.py               # Fixed timestamp for repeatable tests
│   ├── test_notifications.py           # Verify email calls without sending mail
│   ├── test_patch_decorator.py         # Patch temperatures with decorators
│   ├── test_patch_method.py            # Replace a payment gateway method
│   ├── test_payment.py                 # Order processing with a mock gateway
│   ├── test_problem.py                 # Weather test using random temperatures
│   ├── test_retry.py                   # Retry success and three failed attempts
│   ├── test_return_values.py           # Multiple mock responses
│   ├── test_side_effect_func.py        # Responses based on function arguments
│   ├── test_solution_preview.py        # Hot and freezing weather cases
│   ├── test_verify_calls.py            # Call counts and arguments
│   ├── test_verify_payment.py          # Charge amounts and invalid payments
│   └── weather.py                      # Temperature readings and descriptions
│
├── week7/                              # Parametrized tests
│   ├── .gitignore                      # Python cache and environment exclusions
│   ├── README.md                       # Week 7 guide
│   ├── discount.py                     # Discount calculation and validation
│   ├── mathutils.py                    # Factorial and even-number functions
│   ├── test_custom_ids.py              # Custom IDs for user cases
│   ├── test_default_ids.py             # Default pytest IDs for user cases
│   ├── test_discount.py                # Discounts across prices and percentages
│   ├── test_discount_errors.py         # Invalid discount percentages
│   ├── test_factorial.py               # Factorials for multiple inputs
│   ├── test_multi.py                   # Combinations of two parameters
│   ├── test_param.py                   # Even and odd inputs
│   ├── test_param_ids.py               # Named discount cases
│   └── test_param_marks.py             # Expected failure for one parameter set
│
├── Lab7/                               # Access control and shipping rules
│   ├── access.py                       # Access by role and account status
│   ├── test_access_complete.py         # All four role and status combinations
│   ├── test_access_weak.py             # Two basic access cases
│   └── test_shipping_complete.py       # Shipping fees, surcharges and eligibility
│
├── week8_exercise/                     # Data files and parametrized fixtures
│   ├── README.md                       # Week 8 guide
│   ├── logins.csv                      # Login inputs and expected results
│   ├── test_browsers.py                # Simulated browser setup and teardown
│   ├── test_cases.json                 # Text inputs and expected uppercase values
│   ├── test_csv_driven.py              # Login tests loaded from CSV
│   ├── test_data_driven.py             # Uppercase tests loaded from JSON
│   ├── test_param_fixture.py           # Database types supplied by a fixture
│   ├── test_solution_preview.py        # Patched weather readings
│   ├── validate.py                     # Login validation rules
│   └── weather.py                      # Temperature readings and descriptions
│
├── roman_conversion/                   # Roman numeral conversion
│   ├── readme.md                       # Examples and pytest instructions
│   ├── roman.py                        # Validate and convert numerals from I to MMMCMXCIX
│   └── test_roman.py                   # 11 tests for valid values, limits and invalid inputs
│
├── .gitignore                          # Python cache and environment exclusions
└── README.md                           # Coursework overview and test commands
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
