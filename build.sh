#!/bin/bash

echo "=== Python Assistant Build ==="

echo
echo "1. Checking syntax..."
python3 -m py_compile *.py || exit 1

echo
echo "2. Sorting imports..."
isort *.py

echo
echo "3. Formatting code..."
black *.py

echo
echo "4. Checking quality..."
flake8 *.py

if [ $? -eq 0 ]; then
    echo
    echo "=== BUILD SUCCESS ==="
else
    echo
    echo "=== BUILD FAILED ==="
    exit 1
fi
