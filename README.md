# Pattern Extractor

A Python tool designed to automate the extraction of structured data from semi-structured text files and logs.
It allows users to define patterns using regular expressions or keywords to convert raw, unstructured text into easily queryable data formats.

## Features

*   **Pattern Definition**: Define extraction patterns using regular expressions or simple keyword rules within a configuration file.
*   **Flexible Input**: Process multiple input files or live streams (stdin) based on configured patterns.
*   **Structured Output**: Export extracted data into various structured formats like CSV, JSON, or YAML.
*   **Named Fields**: Support for grouping and naming captured data fields from patterns for clarity and structure.
*   **Command-Line Interface**: A user-friendly CLI for easy execution and integration into scripts and automation workflows.

## Installation

1.  **Clone the repository (or download the source code)**:
    ```bash
    git clone https://github.com/your-org/pattern-extractor.git
    cd pattern-extractor
    ```
2.  **Install dependencies**:
    It's recommended to use a virtual environment:
    ```bash
    python -m venv .venv
    source .venv/bin/activate  # On Windows: .venv\Scripts\activate
    pip install -e .
    ```
    This will install the project and its required dependencies.

## Usage

The `pattern-extractor` tool provides a command-line interface.

### Example Configuration File (`config.yaml`)

```yaml
patterns:
  - name: ApacheAccessLog
    regex: '^(?P<ip>\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3}) - - \[(?P<timestamp>.*?)\] "(?P<method>\S+) (?P<path>\S+) (?P<protocol>\S+)" (?P<status>\d{3}) (?P<size>\d+|-)$'
    fields:
      - ip
      - timestamp
      - method
      - path
      - protocol
      - status
      - size
  - name: ErrorMessage
    regex: 'ERROR: (?P<error_code>\d{4}) - (?P<message>.*)$'
    fields:
      - error_code
      - message
```

### Basic Extraction

To extract data from a log file using a configuration file:

```bash
pattern-extractor extract -c config.yaml -i /var/log/apache/access.log -o json > extracted_data.json
```

### Processing from Standard Input

You can also pipe input directly to the tool:

```bash
cat my_logs.txt | pattern-extractor extract -c config.yaml -i - -o csv > extracted_data.csv
```

### Getting Help

```bash
pattern-extractor --help
pattern-extractor extract --help
```

## License

This project is licensed under the MIT License - see the LICENSE (if present) file for details.
