# ft_package

A sample test package created during the 42 Python Piscine (Day 00, exercise 09).

It provides a single function, `count_in_list`, that counts how many times an item appears in a list.

## Installation

Build the package from the `ex09/` directory:

```bash
pip install build
python3 -m build
```

Then install it with one of the two generated files:

```bash
pip install ./dist/ft_package-0.0.1.tar.gz
# or
pip install ./dist/ft_package-0.0.1-py3-none-any.whl
```

Check that it is installed:

```bash
pip list
pip show -v ft_package
```

## Usage / How to test

```python
from ft_package import count_in_list

print(count_in_list(["toto", "tata", "toto"], "toto"))  # 2
print(count_in_list(["toto", "tata", "toto"], "tutu"))  # 0
```

## Project structure

```
ex09/
├── pyproject.toml        # package metadata (name, version, author...)
├── README.md
├── LICENSE
└── ft_package/
    ├── __init__.py       # exposes count_in_list at package level
    └── count_in_list.py  # the function itself
```

## Uninstall

```bash
pip uninstall ft_package
```