"""
Utility functions for the regex tester
"""

import re
from colorama import init, Fore, Back, Style

# Initialize colorama
init(autoreset=True)


def highlight_matches(text, pattern, flags=0):
    """
    Highlight all matches in the text with color

    Args:
        text: The text to search in
        pattern: The regex pattern to match
        flags: Regex flags (e.g., re.IGNORECASE)

    Returns:
        A tuple of (highlighted_text, matches_list)
    """
    try:
        compiled_pattern = re.compile(pattern, flags)
        matches = list(compiled_pattern.finditer(text))

        if not matches:
            return text, []

        # Build highlighted text
        result = []
        last_end = 0

        for match in matches:
            # Add text before match
            result.append(text[last_end:match.start()])
            # Add highlighted match
            result.append(f"{Back.GREEN}{Fore.BLACK}{text[match.start():match.end()]}{Style.RESET_ALL}")
            last_end = match.end()

        # Add remaining text
        result.append(text[last_end:])

        return ''.join(result), matches

    except re.error as e:
        raise ValueError(f"Invalid regex pattern: {e}")


def display_match_info(match, index):
    """
    Display detailed information about a match

    Args:
        match: A regex match object
        index: The match index (0-based)
    """
    print(f"\n{Fore.CYAN}=== Match {index + 1} ==={Style.RESET_ALL}")
    print(f"{Fore.YELLOW}Full match:{Style.RESET_ALL} '{match.group(0)}'")
    print(f"{Fore.YELLOW}Position:{Style.RESET_ALL} {match.start()}-{match.end()}")

    # Display capture groups
    if match.lastindex:
        print(f"\n{Fore.MAGENTA}Capture Groups:{Style.RESET_ALL}")
        for i in range(1, match.lastindex + 1):
            group_value = match.group(i)
            group_name = None

            # Check for named groups
            for name, idx in match.re.groupindex.items():
                if idx == i:
                    group_name = name
                    break

            if group_name:
                print(f"  Group {i} ({Fore.GREEN}{group_name}{Style.RESET_ALL}): '{group_value}'")
            else:
                print(f"  Group {i}: '{group_value}'")

    # Display named groups if any
    if match.groupdict():
        named_groups = match.groupdict()
        if any(v is not None for v in named_groups.values()):
            print(f"\n{Fore.MAGENTA}Named Groups:{Style.RESET_ALL}")
            for name, value in named_groups.items():
                if value is not None:
                    print(f"  {Fore.GREEN}{name}{Style.RESET_ALL}: '{value}'")


def print_success(message):
    """Print a success message in green"""
    print(f"{Fore.GREEN}✓ {message}{Style.RESET_ALL}")


def print_error(message):
    """Print an error message in red"""
    print(f"{Fore.RED}✗ {message}{Style.RESET_ALL}")


def print_info(message):
    """Print an info message in cyan"""
    print(f"{Fore.CYAN}ℹ {message}{Style.RESET_ALL}")


def print_warning(message):
    """Print a warning message in yellow"""
    print(f"{Fore.YELLOW}⚠ {message}{Style.RESET_ALL}")


def get_regex_flags(flags_str):
    """
    Convert a string of flag characters to regex flags

    Args:
        flags_str: String containing flag characters (i, m, s, x)

    Returns:
        Combined regex flags
    """
    flags = 0
    if 'i' in flags_str.lower():
        flags |= re.IGNORECASE
    if 'm' in flags_str.lower():
        flags |= re.MULTILINE
    if 's' in flags_str.lower():
        flags |= re.DOTALL
    if 'x' in flags_str.lower():
        flags |= re.VERBOSE
    return flags
