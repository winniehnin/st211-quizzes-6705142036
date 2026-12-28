# Roman Numeral Conversion

The `convert()` function in [roman.py](roman.py) converts standard uppercase Roman numerals from `I` (1) to `MMMCMXCIX` (3999) into integers.

## Examples

```python
from roman import convert

convert("VI")       # 6
convert("IV")       # 4
convert("MCMXCIV")  # 1994
```

Order matters. In `VI`, the converter adds 1 to 5. In `IV`, it subtracts 1 from 5. Invalid inputs such as `"VX"`, `"IIII"`, `"iv"`, and empty strings raise `ValueError`.

## Running the tests

With pytest installed, run this command from the `roman_conversion` folder.

```powershell
python -m pytest test_roman.py -v
```

The 11 tests in [test_roman.py](test_roman.py) cover valid combinations, both ends of the range, invalid notation, whitespace, and non-string inputs.
