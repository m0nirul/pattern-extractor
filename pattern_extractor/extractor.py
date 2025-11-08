import re
from typing import List, Dict, Any, Optional

from .patterns import Pattern

class Extractor:
    """
    Core class for extracting structured data from text using defined patterns.
    It iterates through a list of patterns and attempts to match them against
    input text, returning structured data upon a successful match.
    """
    def __init__(self, patterns: List[Pattern]):
        if not all(isinstance(p, Pattern) for p in patterns):
            raise TypeError("All items in the patterns list must be instances of Pattern.")
        self.patterns = patterns
        # Pre-process patterns for efficient lookup during extraction
        self._compiled_patterns = [(p.name, p.regex, p.fields) for p in patterns]

    def extract(self, text: str) -> Optional[Dict[str, Any]]:
        """
        Attempts to extract data from a single line or block of text using the
        configured patterns.

        Args:
            text: The input text string to process.

        Returns:
            A dictionary containing 'pattern_name' and 'extracted_data' if a match
            is found, otherwise None. 'extracted_data' is a dictionary mapping
            field names to captured values.
        """
        for pattern_name, compiled_regex, field_names in self._compiled_patterns:
            match = compiled_regex.search(text)
            if match:
                extracted_data: Dict[str, Any] = {}

                # Prioritize named groups from the regex (e.g., (?P<field>...))
                if match.groupdict():
                    extracted_data.update(match.groupdict())
                # If fields are explicitly defined in the Pattern and no named groups
                elif field_names:
                    # Map captured groups by index to defined field names
                    for i, field_name in enumerate(field_names):
                        try:
                            # Group 0 is the entire match, so start from 1 for captured groups
                            extracted_data[field_name] = match.group(i + 1)
                        except IndexError:
                            # This can happen if field_names has more entries than actual groups captured
                            # Could be a misconfiguration or a pattern that doesn't always capture all groups
                            extracted_data[field_name] = None # Explicitly set to None for missing groups
                # Fallback: if no named groups and no explicit field names, capture all groups
                else:
                    groups = match.groups()
                    if groups:
                        # If there's only one capturing group, return it directly under a 'value' key
                        if len(groups) == 1:
                            extracted_data['value'] = groups[0]
                        # If multiple groups, return them as a list under 'values' key
                        else:
                            extracted_data['values'] = list(groups)
                    # If no groups were captured but a match occurred (e.g., a simple keyword match)
                    elif not extracted_data: # Ensure it's not already populated by named groups logic
                        extracted_data['match'] = match.group(0) # Store the entire matched string

                return {
                    "pattern_name": pattern_name,
                    "extracted_data": extracted_data
                }
        return None
