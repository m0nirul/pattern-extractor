import re
from typing import List, Optional

class Pattern:
    """
    Represents a single extraction pattern, defined by a name, a regex,
    and optional field names for capturing groups.
    """
    def __init__(self, name: str, regex_str: str, fields: Optional[List[str]] = None):
        if not isinstance(name, str) or not name:
            raise ValueError("Pattern name must be a non-empty string.")
        if not isinstance(regex_str, str) or not regex_str:
            raise ValueError("Pattern regex_str must be a non-empty string.")

        self.name = name
        self.regex_str = regex_str
        try:
            self.regex = re.compile(regex_str) # Compile regex on creation
        except re.error as e:
            raise ValueError(f"Invalid regex pattern '{regex_str}': {e}") from e
        self.fields = fields if fields is not None else []

    def __repr__(self):
        return f"Pattern(name='{self.name}', regex_str='{self.regex_str}', fields={self.fields})"

    def __eq__(self, other):
        if not isinstance(other, Pattern):
            return NotImplemented
        return (self.name == other.name and
                self.regex_str == other.regex_str and
                self.fields == other.fields)

    def __hash__(self):
        return hash((self.name, self.regex_str, tuple(self.fields)))