# Minimum Operations

## Overview

Given a target count `n` of characters and starting with a single character `H` in a text file, `minOperations(n)` computes the minimum total number of **Copy All** and **Paste** operations needed to reach **exactly `n` `H` characters**.

- **Starting state:** `1` character (`H`), `0` operations.
- **Allowed operations:**
  - **Copy All:** copies the entire current file content (`1` operation).
  - **Paste:** appends the current clipboard content to the file (`1` operation).
- **Impossible / invalid inputs:** If `n <= 1` or `n` is not an integer, returns `0`.

## How It Works

Multiplying the current length `L` by a factor `k` (`k >= 2`) requires:
1. `1` **Copy All** of the current `L` characters, followed by
2. `k - 1` **Paste** operations of those `L` characters,

for a total of `1 + (k - 1) = k` operations. Summing the prime factors of `n` gives the fewest total operations.

## Usage

### Function Signature

```python
def minOperations(n)
```

### Example Test Script (`0-main.py`)

```python
#!/usr/bin/python3
"""
Main file for testing
"""

minOperations = __import__('0-minoperations').minOperations

n = 4
print("Min # of operations to reach {} char: {}".format(n, minOperations(n)))

n = 12
print("Min # of operations to reach {} char: {}".format(n, minOperations(n)))
```

### Running from the Command Line

```bash
chmod +x 0-minoperations.py
./0-main.py
```

## Examples

### `n = 1` -> `0` operations

Already at `1` character (`H`) with no operations needed:

```text
Start: H
Result: 0 operations
```

### `n = 4` -> `4` operations

Prime factors of `4` are `2 + 2 = 4`:

```text
H
  -> Copy All (1) -> Paste (2) => HH
  -> Copy All (3) -> Paste (4) => HHHH
Total: 4 operations
```

### `n = 6` -> `5` operations

Prime factors of `6` are `2 + 3 = 5`:

```text
H
  -> Copy All (1) -> Paste (2) => HH
  -> Copy All (3) -> Paste (4) -> Paste (5) => HHHHHH
Total: 5 operations
```

### `n = 9` -> `6` operations

Prime factors of `9` are `3 + 3 = 6`:

```text
H
  -> Copy All (1) -> Paste (2) -> Paste (3) => HHH
  -> Copy All (4) -> Paste (5) -> Paste (6) => HHHHHHHHH
Total: 6 operations
```

### `n = 12` -> `7` operations

Prime factors of `12` are `2 + 2 + 3 = 7`:

```text
H
  -> Copy All (1) -> Paste (2) => HH
  -> Copy All (3) -> Paste (4) => HHHH
  -> Copy All (5) -> Paste (6) -> Paste (7) => HHHHHHHHHHHH
Total: 7 operations
```

### `n = 0` or `n = -5` -> `0` operations

Impossible targets return `0`:

```text
minOperations(0)  -> 0
minOperations(-5) -> 0
```

## Repository Details

- **Repository:** `alche-interview`
- **Directory:** `minimum_operations`
- **File:** `0-minoperations.py`
