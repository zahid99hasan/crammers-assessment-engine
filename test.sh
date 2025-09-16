#!/bin/bash
export PYTHONPATH=.
export ENV=test

echo "--- Running test setup script ---"
python tests/setup_test_db.py

echo "--- Running tests ---"
/.ve/bin/pytest
