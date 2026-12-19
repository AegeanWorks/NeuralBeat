#!/usr/bin/env python
"""
NeuralBeat Test Runner
======================

Runs all unit tests for the NeuralBeat project.

Usage:
    python run_tests.py
    python run_tests.py -v    # Verbose output
    python run_tests.py tests/test_dsp_generators.py -k noise
"""
import subprocess
import sys
import os

# Ensure we're in the project root
project_root = os.path.dirname(os.path.abspath(__file__))
os.chdir(project_root)


def main():
    print("=" * 60)
    print("NeuralBeat Test Suite")
    print("=" * 60)
    print()

    args = sys.argv[1:]
    verbose = "-v" in args or "--verbose" in args
    extra = [a for a in args if a not in ("-v", "--verbose")]
    command = [sys.executable, "-m", "pytest", "tests"]
    if verbose:
        command.append("-v")
    command.extend(extra)

    try:
        result = subprocess.run(command, cwd=project_root, timeout=600)
    except subprocess.TimeoutExpired:
        print()
        print("=" * 60)
        print("Test suite timed out after 600 seconds.")
        print("Fix: run a subset directly, e.g. python -m pytest tests/test_utils.py")
        print("=" * 60)
        sys.exit(1)

    print()
    print("=" * 60)
    if result.returncode == 0:
        print("All tests passed!")
    else:
        print("Some tests failed.")
    print("=" * 60)

    sys.exit(result.returncode)


if __name__ == '__main__':
    main()
