import re
import sys

class PatternExtractor:
    """
    Core class for extracting data from text content using defined patterns.

    Initializes with a set of compiled regular expressions and corresponding
    field names. Provides methods to extract structured data from raw text
    or directly from files.
    """
    def __init__(self, patterns):
        """
        Initializes the PatternExtractor with a list of compiled patterns.

        Args:
            patterns (list): A list of tuples, where each tuple contains
                             (pattern_name, compiled_regex, field_names).
                             `compiled_regex` is an `re.Pattern` object,
                             and `field_names` is a list of strings for capture groups.
        """
        self.patterns = patterns # patterns is a list of (name, regex_obj, field_names)

    def extract(self, text_content):
        """
        Extracts data from a given text content using the configured patterns.

        Iterates through all defined patterns and attempts to find all matches
        within the provided text. For each match, it captures the named fields
        into a dictionary.

        Args:
            text_content (str): The text string from which to extract data.

        Returns:
            list: A list of dictionaries, where each dictionary represents
                  a matched pattern and its extracted fields. Each dictionary
                  includes a `_pattern_name` key to identify the source pattern.
                  Returns an empty list if no matches are found.
        """
        results = []
        for name, regex, field_names in self.patterns:
            for match in regex.finditer(text_content):
                data = {"_pattern_name": name}
                for i, field_name in enumerate(field_names):
                    try:
                        data[field_name] = match.group(i + 1) # Group 0 is full match
                    except IndexError:
                        data[field_name] = None # Field not captured if group not present
                results.append(data)
        return results

    def extract_from_file(self, file_path):
        """
        Extracts data from a specified file path.

        Reads the entire content of the file and then delegates to the `extract`
        method for processing.

        Args:
            file_path (str): The path to the text file to process.

        Returns:
            list: A list of dictionaries with extracted data, similar to `extract`.
                  Returns an empty list if the file cannot be read or no data is extracted.
        """
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                content = f.read()
            return self.extract(content)
        except FileNotFoundError:
            print(f"Error: File not found at {file_path}", file=sys.stderr)
            return []
        except Exception as e:
            print(f"Error reading file {file_path}: {e}", file=sys.stderr)
            return []
