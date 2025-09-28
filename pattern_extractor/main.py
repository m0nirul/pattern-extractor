import click
import os
import yaml
import re
import sys
import csv
import json

def load_config(config_path):
    """Loads patterns from a YAML configuration file."""
    if not os.path.exists(config_path):
        raise FileNotFoundError(f"Configuration file not found: {config_path}")

    with open(config_path, 'r', encoding='utf-8') as f:
        config = yaml.safe_load(f)

    if 'patterns' not in config or not isinstance(config['patterns'], list):
        raise ValueError("Config file must contain a 'patterns' list.")
    
    # Compile regex patterns for efficiency
    for pattern_def in config['patterns']:
        if 'regex' in pattern_def:
            try:
                pattern_def['_compiled_regex'] = re.compile(pattern_def['regex'])
            except re.error as e:
                raise ValueError(f"Invalid regex in pattern '{pattern_def.get('name', 'unnamed')}': {e}")
    return config

def extract_data_from_text(text_lines, config):
    """Extracts data from an iterable of text lines using defined patterns.

    Args:
        text_lines (iterable): An iterable yielding lines of text.
        config (dict): The loaded configuration containing patterns.

    Returns:
        list: A list of dictionaries, where each dictionary represents an extracted record.
    """
    extracted_records = []
    for i, line in enumerate(text_lines):
        line = line.strip()
        if not line:
            continue

        for pattern_def in config['patterns']:
            compiled_regex = pattern_def.get('_compiled_regex')
            if not compiled_regex:
                click.echo(f"Warning: Pattern '{pattern_def.get('name', 'unnamed')}' has no compiled regex. Skipping.", err=True)
                continue

            match = compiled_regex.match(line)
            if match:
                record = {'_source_line': line, '_pattern_name': pattern_def.get('name', 'unknown')}
                
                # Extract named groups from regex
                for k, v in match.groupdict().items():
                    record[k] = v
                
                # If 'fields' are specified, filter/order them
                if 'fields' in pattern_def and pattern_def['fields']:
                    filtered_record = {'_source_line': line, '_pattern_name': record['_pattern_name']}
                    for field in pattern_def['fields']:
                        if field in record:
                            filtered_record[field] = record[field]
                    record = filtered_record

                extracted_records.append(record)
                # Stop after the first match for a line, or allow multiple? 
                # For now, first match wins for a given line.
                break 
    return extracted_records

def save_output(data, output_format, output_stream):
    """Saves the extracted data to the specified output stream in the given format."""
    if not data:
        return

    if output_format == 'json':
        json.dump(data, output_stream, indent=4)
        output_stream.write('\n') # Ensure a newline at the end
    elif output_format == 'csv':
        # Determine fieldnames from all records to ensure all columns are present
        fieldnames = sorted(list(set(field for record in data for field in record.keys())))
        writer = csv.DictWriter(output_stream, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(data)
    elif output_format == 'yaml':
        yaml.dump(data, output_stream, default_flow_style=False, sort_keys=False)
    else:
        raise ValueError(f"Unsupported output format: {output_format}")


@click.group()
@click.version_option()
def cli():
    """Pattern Extractor: Define, extract, and structure data from text files and logs."""
    pass


@cli.command('extract')
@click.option('-c', '--config', 'config_path', type=click.Path(exists=True, readable=True), required=True,
              help='Path to the pattern configuration file (YAML).')
@click.option('-i', '--input', 'input_path', type=click.Path(readable=True), default='-', 
              help='Input file to process. Use "-" for standard input (stdin).')
@click.option('-o', '--output-format', type=click.Choice(['csv', 'json', 'yaml']), default='json',
              help='Output format for extracted data.')
def extract(config_path, input_path, output_format):
    """Extracts data from input based on patterns defined in a configuration file."""
    try:
        config = load_config(config_path)
    except (FileNotFoundError, ValueError) as e:
        click.echo(f"Error loading configuration: {e}", err=True)
        sys.exit(1)

    if input_path == '-':
        input_stream = sys.stdin
        click.echo("Reading from stdin... (Press Ctrl+D to finish)", err=True)
    else:
        try:
            input_stream = open(input_path, 'r', encoding='utf-8')
        except IOError as e:
            click.echo(f"Error opening input file '{input_path}': {e}", err=True)
            sys.exit(1)

    try:
        extracted_data = extract_data_from_text(input_stream, config)
        save_output(extracted_data, output_format, sys.stdout)
    except Exception as e:
        click.echo(f"An error occurred during extraction or output: {e}", err=True)
        sys.exit(1)
    finally:
        if input_path != '-':
            input_stream.close()


if __name__ == '__main__':
    cli()
