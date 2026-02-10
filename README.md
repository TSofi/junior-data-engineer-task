# Pandas Recruitment Task: Virtual Columns

This is my solution for the Junior Data Engineer test task.

## The Task

I needed to write a Python function `add_virtual_column` that extends a pandas DataFrame with a calculated column based on a string formula.

**Requirements:**

- The function takes 3 arguments: the dataframe, the formula (like `"col_a + col_b"`), and the new column name.
- It must support three operations: addition (`+`), subtraction (`-`), and multiplication (`*`).
- **Validation:** It should only accept column names with letters and underscores.
- **Error Handling:** If the formula is wrong, the column doesn't exist, or the names are invalid, the function must return an empty DataFrame (not raise an error).

## My Solution

Instead of using complex Regular Expressions (Regex), I decided to write a simple parser using standard string methods.

**How it works:**

1.  **Validation:** It checks if the `new_column` name is valid using `.isidentifier()` (to make sure it's a valid Python variable name).
2.  **Parsing:** It detects the operator (`+`, `-`, `*`) and splits the string to find the two column names.
3.  **Safety:** It uses `try-except` to catch errors and returns an empty DataFrame if something breaks, as requested.

## Project Structure

- `solution.py` - Contains my `add_virtual_column` function.
- `test_virtual_column.py` - The unit tests provided in the task.

## How to Run

You need `pandas` and `pytest` installed.

1.  Clone the repo.
2.  Install requirements (if needed):
    ```bash
    pip install pandas pytest
    ```
3.  Run the tests using this command:
    ```bash
    python -m pytest
    ```
