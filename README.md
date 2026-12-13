# ALCHE Interview

## Overview

This repository (`alche-interview`) contains technical interview, algorithm, and data structure problem solutions implemented in Python. Each problem lives in its own dedicated subdirectory with its implementation, documentation, and local test scripts.

## Repository Structure

```text
alche-interview/
├── README.md
└── minimum_operations/
    ├── README.md
    └── 0-minoperations.py
```

## Problems & Modules

| Directory | Problem | Entry File | Summary |
| :--- | :--- | :--- | :--- |
| `minimum_operations/` | Minimum Operations | `0-minoperations.py` | Computes the fewest Copy All and Paste steps to reach `n` `H` characters from a single `H`. |

## Usage

Navigate into a problem folder and run its test script or import its function:

```bash
cd minimum_operations
./0-main.py
```

Or import directly from Python:

```python
minOperations = __import__('0-minoperations').minOperations
print(minOperations(12))
```

## Standards & Conventions

- Python 3 scripts start with `#!/usr/bin/python3` and end with a newline.
- Executable files use `chmod +x <file>.py`.
- Modules, classes, and functions include docstrings and follow PEP 8 style guidelines.