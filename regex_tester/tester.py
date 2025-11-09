"""
Core regex testing functionality
"""

import re
from .utils import highlight_matches, display_match_info, print_error, print_success, print_info


class RegexTester:
    """Main class for testing regular expressions"""

    def __init__(self):
        self.pattern = None
        self.text = None
        self.flags = 0
        self.compiled_pattern = None

    def set_pattern(self, pattern, flags=0):
        """
        Set the regex pattern to test

        Args:
            pattern: The regex pattern string
            flags: Regex flags (combined with |)

        Returns:
            True if pattern is valid, False otherwise
        """
        try:
            self.pattern = pattern
            self.flags = flags
            self.compiled_pattern = re.compile(pattern, flags)
            return True
        except re.error as e:
            print_error(f"Invalid regex pattern: {e}")
            return False

    def set_text(self, text):
        """Set the text to test against"""
        self.text = text

    def test(self, display_results=True):
        """
        Test the current pattern against the current text

        Args:
            display_results: Whether to display the results

        Returns:
            A tuple of (highlighted_text, matches_list)
        """
        if not self.pattern:
            print_error("No pattern set")
            return None, []

        if self.text is None:
            print_error("No text set")
            return None, []

        try:
            highlighted_text, matches = highlight_matches(self.text, self.pattern, self.flags)

            if display_results:
                self._display_results(highlighted_text, matches)

            return highlighted_text, matches

        except ValueError as e:
            print_error(str(e))
            return None, []

    def _display_results(self, highlighted_text, matches):
        """Display the test results"""
        print("\n" + "=" * 60)
        print(f"Pattern: {self.pattern}")

        if self.flags:
            flag_str = self._get_flag_string()
            print(f"Flags: {flag_str}")

        print("=" * 60)

        if not matches:
            print_info("No matches found")
            print(f"\nText:\n{self.text}")
        else:
            print_success(f"Found {len(matches)} match(es)")
            print(f"\nHighlighted text:")
            print(highlighted_text)

            # Display detailed match information
            for idx, match in enumerate(matches):
                display_match_info(match, idx)

        print("\n" + "=" * 60)

    def _get_flag_string(self):
        """Get a human-readable string of active flags"""
        flags = []
        if self.flags & re.IGNORECASE:
            flags.append("IGNORECASE")
        if self.flags & re.MULTILINE:
            flags.append("MULTILINE")
        if self.flags & re.DOTALL:
            flags.append("DOTALL")
        if self.flags & re.VERBOSE:
            flags.append("VERBOSE")
        return ", ".join(flags) if flags else "None"

    def find_all(self):
        """
        Find all matches in the text

        Returns:
            List of match objects
        """
        if not self.compiled_pattern or self.text is None:
            return []

        return list(self.compiled_pattern.finditer(self.text))

    def replace(self, replacement, count=0):
        """
        Replace matches with a replacement string

        Args:
            replacement: The replacement string (can include backreferences)
            count: Maximum number of replacements (0 = all)

        Returns:
            The text with replacements made
        """
        if not self.compiled_pattern or self.text is None:
            return self.text

        try:
            result = self.compiled_pattern.sub(replacement, self.text, count=count)
            print_success(f"Replacement complete")
            print(f"\nResult:\n{result}")
            return result
        except re.error as e:
            print_error(f"Replacement error: {e}")
            return self.text

    def split(self, maxsplit=0):
        """
        Split the text using the pattern as delimiter

        Args:
            maxsplit: Maximum number of splits (0 = all)

        Returns:
            List of split parts
        """
        if not self.compiled_pattern or self.text is None:
            return [self.text]

        parts = self.compiled_pattern.split(self.text, maxsplit=maxsplit)
        print_success(f"Split into {len(parts)} part(s)")
        for idx, part in enumerate(parts):
            print(f"\nPart {idx + 1}: '{part}'")
        return parts
