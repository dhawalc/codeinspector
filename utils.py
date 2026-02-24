# utils.py
"""
Module for utility functions used in CodeInspector project.
"""

import os
from typing import List


def check_pep8_compliance(file_path: str) -> bool:
    """
    Checks if a file is compliant with PEP8 standards.

    :param file_path: Path to the Python file to be checked.
    :return: True if PEP8 compliance, False otherwise.
    """
    try:
        import pep8
    except ImportError:
        raise Exception("PEP8 module not installed. Please install it using pip: pip install pep8")

    checker = pep8.Checker(file_path, apply_default_config=False)
    for error in checker.iter_errors():
        return False

    return True


def lint_code(code: str) -> None:
    """
    Lints the provided code snippet and raises a SyntaxError on any issues found.

    :param code: Code to be linted.
    """
    try:
        from flake8.main import application as Flake8
    except ImportError:
        raise Exception("flake8 module not installed. Please install it using pip: pip install flake8")

    parser = Flake8.Flake8()
    result = parser.run(args=['--show-source', '--select=E901,E999', code])
    if result['status'] != 0:
        raise SyntaxError(result['stderr'])