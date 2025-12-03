import argparse
import sys
import json
import csv
import yaml # Assuming this is used for YAML output

from .extractor import PatternExtractor
from .patterns import load_patterns

def main():
    """
    Main entry point for the Pattern Extractor command-line interface.

    Parses command-line arguments, loads extraction patterns from a configuration
    file, processes input files or streams, and exports the extracted data
    in a specified format.

    The tool supports reading patterns from YAML/JSON config, processing multiple
    input files or stdin, and outputting results in JSON, CSV, or YAML format
    to stdout or a specified file.
    """
    parser = argparse.ArgumentParser(
        description="Extract structured data from text files using defined patterns."
    )
    parser.add_argument(
        "patterns_config",
        help="Path to the YAML or JSON configuration file defining extraction patterns."
    )
    parser.add_argument(
        "input_files",
        nargs="*",
        help="One or more input text files to process. If none, reads from stdin."
    )
    parser.add_argument(
        "-o", "--output",
        help="Path to an output file. If not specified, prints to stdout."
    )
    parser.add_argument(
        "-f", "--format",
        choices=["json", "csv", "yaml"],
        default="json",
        help="Output format for the extracted data (default: json)."
    )

    args = parser.parse_args()

    # Load patterns
    try:
        patterns = load_patterns(args.patterns_config)
        extractor = PatternExtractor(patterns)
    except Exception as e:
        print(f"Error loading patterns: {e}", file=sys.stderr)
        sys.exit(1)

    all_extracted_data = []

    # Process input
    if args.input_files:
        for file_path in args.input_files:
            try:
                extracted_data = extractor.extract_from_file(file_path)
                if extracted_data:
                    all_extracted_data.extend(extracted_data)
            except Exception as e:
                print(f"Error processing file '{file_path}': {e}", file=sys.stderr)
    else:
        # Read from stdin
        print("Reading from stdin. Press Ctrl+D (or Ctrl+Z on Windows) to finish.")
        content = sys.stdin.read()
        extracted_data = extractor.extract(content)
        if extracted_data:
            all_extracted_data.extend(extracted_data)

    # Output results
    output_content = ""
    if args.format == "json":
        output_content = json.dumps(all_extracted_data, indent=2)
    elif args.format == "csv":
        if all_extracted_data:
            # Assuming all dicts have the same keys for CSV header
            fieldnames = sorted(list(set(k for d in all_extracted_data for k in d.keys())))
            import io
            output_buffer = io.StringIO()
            writer = csv.DictWriter(output_buffer, fieldnames=fieldnames)
            writer.writeheader()
            writer.writerows(all_extracted_data)
            output_content = output_buffer.getvalue()
        else:
            output_content = "" # Empty CSV
    elif args.format == "yaml":
        output_content = yaml.dump(all_extracted_data, indent=2)

    if args.output:
        try:
            with open(args.output, "w") as f:
                f.write(output_content)
        except Exception as e:
            print(f"Error writing to output file '{args.output}': {e}", file=sys.stderr)
            sys.exit(1)
    else:
        print(output_content)

if __name__ == "__main__":
    main()
