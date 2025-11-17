# Pattern Extractor

A Python tool to define, extract, and structure data from semi-structured text files and logs using user-defined patterns.

## Features

*   Define extraction patterns using regular expressions or simple keyword rules within a configuration file.
*   Process multiple input files or live streams based on configured patterns.
*   Export extracted data into various structured formats like CSV, JSON, or YAML.
*   Support for grouping and naming captured data fields from patterns.
*   Command-line interface for easy execution and integration into scripts.

## Installation

1.  **Clone the repository:**
    ```bash
    git clone https://github.com/your-username/pattern-extractor.git
    cd pattern-extractor
    ```

2.  **Install dependencies:**
    ```bash
    pip install -r requirements.txt
    ```

3.  **Install the package (optional, for CLI access from anywhere):**
    ```bash
    pip install .
    ```

## Usage

`pattern-extractor` is a command-line tool. It requires a configuration file that defines your patterns and input sources, and optionally specifies output format and destination.

### Basic Command

```bash
python -m pattern_extractor --config config.yaml --input my_logs.txt --output extracted_data.json
```

Or, if installed:

```bash
pattern-extractor --config config.yaml --input my_logs.txt --output extracted_data.json
```

### Command-line Arguments

*   `-c`, `--config`: Path to the YAML configuration file (required).
*   `-i`, `--input`: Path to the input file(s) or directory. Can be specified multiple times. Supports glob patterns.
*   `-o`, `--output`: Path to the output file. The format is inferred from the extension (e.g., `.json`, `.csv`, `.yaml`).
*   `-f`, `--format`: Explicitly set output format (e.g., `json`, `csv`, `yaml`). Overrides file extension inference.
*   `-s`, `--stream`: Read from standard input (stdin) continuously.
*   `-v`, `--verbose`: Enable verbose output for debugging.

### Defining Patterns

The core of `pattern-extractor` is its YAML configuration file. This file defines the patterns to search for, how to name the extracted fields, and optional filtering rules.

Each pattern is defined under the `patterns` key, with a unique name for the pattern itself.

```yaml
# config.yaml

patterns:
  # Pattern to extract log level, timestamp, and message from a common log format
  log_entry:
    regex: '^(\\S+) (\\d{4}-\\d{2}-\\d{2} \\d{2}:\\d{2}:\\d{2},\\d{3}) (.*)$'
    fields:
      - level
      - timestamp
      - message
    # Optional: filter by keywords if you only want specific log levels, for example
    # keywords:
    #   include: ["ERROR", "WARN"]
    #   exclude: ["DEBUG"]

  # Pattern to extract specific key-value pairs from a configuration line
  config_setting:
    regex: '^\\s*([a-zA-Z_]+)\\s*=\\s*(.+)\\s*$'
    fields:
      - setting_name
      - setting_value

  # Pattern with a simple keyword match (no explicit regex needed for simple cases)
  error_summary:
    keywords:
      include: ["ERROR", "Exception"]
    # No 'fields' needed if you just want to capture the whole matching line,
    # or if you want to apply more complex extraction based on other patterns.
    # However, you can still define fields if the keyword implies a structure to capture.
    regex: '^.*ERROR: (.*)$' # If you want to capture the specific error message after 'ERROR:'
    fields:
      - error_description

# Optional: Define global output settings
output_settings:
  format: csv
  headers: true # Include headers in CSV output

```

**Pattern Definition Keys:**

*   `regex` (string, optional): A regular expression string used to match and capture data. Named capture groups `(?P<name>...)` in the regex will automatically be mapped to field names.
*   `fields` (list of strings, optional): A list of names for the captured groups in the `regex`. The order must match the order of capturing groups in the `regex`.
*   `keywords` (object, optional): Define keyword-based matching.
    *   `include` (list of strings, optional): The line must contain *any* of these keywords to match.
    *   `exclude` (list of strings, optional): The line must *not* contain *any* of these keywords to match.

## Examples

Coming soon!

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## License

This project is licensed under the MIT License - see the LICENSE file for details.
