"""
main.py: The main entry point for CodeInspector project.

This script handles command-line arguments and orchestrates
the static code analysis of a Python project.
"""

from argparse import ArgumentParser
import logging
from utils import lint_code, format_code

# Configure logging to output only error messages (WARNING level)
logging.basicConfig(level=logging.WARNING)

def analyze_project(file_paths: list) -> None:
    """
    Analyzes the provided file paths for PEP8 compliance and code formatting.

    Args:
        file_paths (list): A list of file paths to be analyzed.
    
    Returns:
        None
    """
    for file_path in file_paths:
        try:
            # Linting - Check for PEP8 compliance
            lint_result = lint_code(file_path)
            if not lint_result.success:
                logging.error(f"Linting failed: {file_path}")
                continue
            
            # Code Formatting
            formatted_code = format_code(file_path, lint_result.code_lines_to_fix)
            
            if formatted_code:
                with open(file_path, 'w') as f:
                    f.write(formatted_code)

        except Exception as e:
            logging.error(f"An error occurred while processing {file_path}: {e}")

def main() -> None:
    """
    Main function to parse command-line arguments and run static code analysis.
    """
    parser = ArgumentParser(description="CodeInspector - Static Code Analysis Tool")
    
    # Add subparsers for different commands (e.g., lint, format)
    parser.add_subparser("lint", help="Lint the provided files.")
    parser.add_subparser("format", help="Format the provided files.")

    args = parser.parse_args()

    if not args.command:
        logging.error("No analysis command specified. Use 'lint' or 'format'.")
        return

    file_paths = [args.file_path]  # Placeholder, should be parsed from CLI arguments
    analyze_project(file_paths)

if __name__ == "__main__":
    main()