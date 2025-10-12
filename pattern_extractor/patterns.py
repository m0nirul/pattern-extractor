import re
from typing import List, Optional


class Pattern:
    """
    Represents a single extraction pattern with its name, regex, and field names.
    """
    def __init__(self,
                 name: str,
                 regex: str,
                 fields: Optional[List[str]] = None,
                 flags: int = 0):
        if not name:
            raise ValueError("Pattern name cannot be empty.")
        if not regex:
            raise ValueError("Pattern regex cannot be empty.")

        self.name = name
        self.regex = regex
        self.fields = fields if fields is not None else []
        self.flags = flags
        self._compiled_regex = self._compile_regex()

        num_groups = self._compiled_regex.groups
        if self.fields:
            if len(self.fields) != num_groups:
                raise ValueError(
                    f"Number of fields ({len(self.fields)}) does not match "
                    f"number of capture groups ({num_groups}) for pattern '{self.name}'."
                )
        elif num_groups > 0:
            # If fields are not provided but groups exist, we should at least acknowledge it
            pass

    def _compile_regex(self) -> re.Pattern:
        """
        Compiles the regex string for efficient matching.
        """
        try:
            return re.compile(self.regex, self.flags)
        except re.error as e:
            raise ValueError(f"Invalid regex for pattern '{self.name}': {e}") from e

    def match(self, text: str) -> Optional[re.Match]:
        """
        Attempts to find the pattern against the given text.
        Returns a re.Match object if found, otherwise None.
        """
        return self._compiled_regex.search(text)

    def __repr__(self) -> str:
        return (
            f"Pattern(name='{self.name}', regex='{self.regex}', "
            f"fields={self.fields}, flags={self.flags})"
        )
