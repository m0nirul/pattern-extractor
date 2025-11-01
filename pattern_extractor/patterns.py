import re
import logging

logger = logging.getLogger(__name__)

class Pattern:
    def __init__(self, name: str, pattern_str: str, fields: list = None):
        self.name = name
        self.pattern_str = pattern_str
        self.fields = fields if fields is not None else []
        self.regex = None
        self.is_valid = False  # Flag to indicate successful compilation

        try:
            self.regex = re.compile(pattern_str)
            self.is_valid = True
        except re.error as e:
            logger.error(f"Invalid regex pattern for '{self.name}': '{pattern_str}' - Error: {e}")
            # self.regex remains None and self.is_valid is False

    def match(self, text: str) -> dict | None:
        if not self.is_valid or not self.regex:  # Ensure pattern was compiled successfully
            return None
        
        match = self.regex.search(text)
        if match:
            extracted_data = {}
            if self.fields:
                # If specific fields are defined, try to extract them.
                # Use groupdict().get() for safer access to optional named groups,
                # returning None if the group is not present in this specific match.
                for field_name in self.fields:
                    value = match.groupdict().get(field_name)
                    if value is None:
                        logger.debug(f"Field '{field_name}' not found in match for pattern '{self.name}'.")
                    extracted_data[field_name] = value
            else:
                # If no specific fields are defined, capture all named groups
                extracted_data.update(match.groupdict())
            return extracted_data
        return None

def load_patterns_from_config(config_data: dict) -> list['Pattern']:
    """
    Loads patterns from a dictionary configuration.
    Expected config structure:
    patterns:
      - name: my_pattern
        pattern: "REGEX_STRING_WITH_(?P<field>...)"
        fields: [field1, field2]
    """
    patterns = []
    if 'patterns' in config_data and isinstance(config_data['patterns'], list):
        for pattern_config in config_data['patterns']:
            name = pattern_config.get('name')
            pattern_str = pattern_config.get('pattern')
            fields = pattern_config.get('fields')

            # Ensure both name and pattern string are provided and not None
            if name and pattern_str is not None:
                pattern_instance = Pattern(name, pattern_str, fields)
                if pattern_instance.is_valid:  # Only add patterns that compiled successfully
                    patterns.append(pattern_instance)
                else:
                    logger.warning(f"Skipping invalid pattern '{name}' due to compilation errors.")
            else:
                logger.warning(f"Skipping malformed pattern entry (missing name or pattern string): {pattern_config}")
    return patterns
