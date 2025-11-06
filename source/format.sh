#!/bin/bash
# Format Python code using black, isort, and check with flake8

echo "Running black..."
black .

echo "Running isort..."
isort --profile="black" .  --skip .venv

echo "Running flake8..."
flake8 . --exclude .venv

echo "Formatting and linting complete."
