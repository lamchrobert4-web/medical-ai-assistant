#!/bin/bash

echo "=== Checking syntax ==="
python3 -m py_compile *.py || exit 1

echo
echo "=== Sorting imports ==="
isort *.py

echo
echo "=== Formatting ==="
black *.py

echo
echo "=== Linting ==="
flake8 *.py

echo
echo "=== Starting Assistant ==="
python3 assistant.py
