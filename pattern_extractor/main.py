# pattern_extractor/main.py

import argparse
from . import __version__
from .patterns import load_patterns

def main():
    """Main entry point for the pattern-extractor command-line tool."""
    parser = argparse.ArgumentParser(
        prog="pattern-extractor",
        description="A Python tool to define, extract, and structure data from semi-structured text files and logs.",
        epilog="For more information, visit the project repository."
    )

    parser.add_argument(
        "-v", "--version", action="version", version=f"%(prog)s {__version__}"
    )
    parser.add_argument(
        "-c", "--config", type=str, required=True,
        help="Path to the configuration file defining extraction patterns (e.g., patterns.yaml)."
    )
    # Future arguments: input files/streams, output format, etc.

    args = parser.parse_args()

    print(f"Pattern Extractor v{__version__}")
    print(f"Attempting to load patterns from: {args.config}")

    patterns = load_patterns(args.config)
    if not patterns:
        print("No patterns loaded. The configuration might be empty or invalid.")
        # In a real scenario, this might be an error or just an empty run
    else:
        print(f"Loaded {len(patterns)} pattern groups.") # Placeholder, as load_patterns returns dict

    print("Core extraction logic will be implemented in future steps.")


if __name__ == "__main__":
    main()
