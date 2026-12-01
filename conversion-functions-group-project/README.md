# Conversion Functions: Group Project

**Course:** CS 362, Software Engineering II (Fall 2025) · **Language:** Python
**Team:** Brandon Smith, Benjamin Joseph, Michael Hoppes

A team project to implement three conversion functions from a written specification, without using Python's built-in conversion shortcuts, and to back them with a thorough unit-test suite that runs automatically on every push.

## The functions (`task.py`)

- **`conv_num(num_str)`** converts a string to an integer or float. It handles decimal, floating-point and hexadecimal (`0x…`) formats, including negatives, and returns `None` for invalid input such as stray characters, whitespace, multiple decimal points or non-string types.
- **`my_datetime(num_sec)`** converts seconds since the Unix epoch into a `MM-DD-YYYY` date string, with its own leap-year logic (`is_leap_year`).
- **`conv_endian(num, endian='big')`** converts an integer to a hexadecimal string in big- or little-endian byte order.

## Testing and CI

- **`tests.py`** contains 66 `unittest` cases covering valid inputs, edge cases and invalid input for each function.
- A GitHub Actions workflow ([`.github/workflows/conversion-functions-tests.yml`](../.github/workflows/conversion-functions-tests.yml)) lints the code with flake8 and runs the full test suite on every push that changes this project.

## How to run

```bash
python -m unittest tests -v
```
