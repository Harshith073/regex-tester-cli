"""
Pattern library manager for storing and retrieving regex patterns
"""

import json
import os
from pathlib import Path
from .utils import print_success, print_error, print_info
from colorama import Fore, Style


class PatternLibrary:
    """Manages a library of saved regex patterns"""

    def __init__(self, library_path=None):
        """
        Initialize the pattern library

        Args:
            library_path: Path to the library JSON file (default: ~/.regex_patterns.json)
        """
        if library_path is None:
            library_path = Path.home() / ".regex_patterns.json"
        else:
            library_path = Path(library_path)

        self.library_path = library_path
        self.patterns = self._load_library()

    def _load_library(self):
        """Load the pattern library from disk"""
        if not self.library_path.exists():
            return {}

        try:
            with open(self.library_path, 'r') as f:
                return json.load(f)
        except (json.JSONDecodeError, IOError) as e:
            print_error(f"Error loading library: {e}")
            return {}

    def _save_library(self):
        """Save the pattern library to disk"""
        try:
            # Create directory if it doesn't exist
            self.library_path.parent.mkdir(parents=True, exist_ok=True)

            with open(self.library_path, 'w') as f:
                json.dump(self.patterns, f, indent=2)
            return True
        except IOError as e:
            print_error(f"Error saving library: {e}")
            return False

    def add_pattern(self, name, pattern, description="", flags="", category="general"):
        """
        Add a pattern to the library

        Args:
            name: Unique name for the pattern
            pattern: The regex pattern string
            description: Optional description of what the pattern matches
            flags: String of flag characters (i, m, s, x)
            category: Category for organizing patterns

        Returns:
            True if successful, False otherwise
        """
        if name in self.patterns:
            print_warning(f"Pattern '{name}' already exists. Use update to modify.")
            return False

        self.patterns[name] = {
            "pattern": pattern,
            "description": description,
            "flags": flags,
            "category": category
        }

        if self._save_library():
            print_success(f"Pattern '{name}' added to library")
            return True
        return False

    def get_pattern(self, name):
        """
        Get a pattern from the library

        Args:
            name: The pattern name

        Returns:
            Pattern dictionary or None if not found
        """
        return self.patterns.get(name)

    def delete_pattern(self, name):
        """
        Delete a pattern from the library

        Args:
            name: The pattern name

        Returns:
            True if successful, False otherwise
        """
        if name not in self.patterns:
            print_error(f"Pattern '{name}' not found")
            return False

        del self.patterns[name]

        if self._save_library():
            print_success(f"Pattern '{name}' deleted from library")
            return True
        return False

    def update_pattern(self, name, pattern=None, description=None, flags=None, category=None):
        """
        Update an existing pattern

        Args:
            name: The pattern name
            pattern: New pattern (optional)
            description: New description (optional)
            flags: New flags (optional)
            category: New category (optional)

        Returns:
            True if successful, False otherwise
        """
        if name not in self.patterns:
            print_error(f"Pattern '{name}' not found")
            return False

        if pattern is not None:
            self.patterns[name]["pattern"] = pattern
        if description is not None:
            self.patterns[name]["description"] = description
        if flags is not None:
            self.patterns[name]["flags"] = flags
        if category is not None:
            self.patterns[name]["category"] = category

        if self._save_library():
            print_success(f"Pattern '{name}' updated")
            return True
        return False

    def list_patterns(self, category=None):
        """
        List all patterns in the library

        Args:
            category: Optional category filter

        Returns:
            List of pattern names
        """
        if not self.patterns:
            print_info("No patterns in library")
            return []

        # Filter by category if specified
        patterns_to_show = self.patterns
        if category:
            patterns_to_show = {
                name: data for name, data in self.patterns.items()
                if data.get("category") == category
            }

        if not patterns_to_show:
            print_info(f"No patterns in category '{category}'")
            return []

        # Group by category
        by_category = {}
        for name, data in patterns_to_show.items():
            cat = data.get("category", "general")
            if cat not in by_category:
                by_category[cat] = []
            by_category[cat].append((name, data))

        # Display patterns
        print("\n" + "=" * 70)
        print(f"{Fore.CYAN}Pattern Library{Style.RESET_ALL}")
        print("=" * 70)

        for cat in sorted(by_category.keys()):
            print(f"\n{Fore.YELLOW}[{cat.upper()}]{Style.RESET_ALL}")
            for name, data in sorted(by_category[cat]):
                print(f"\n  {Fore.GREEN}{name}{Style.RESET_ALL}")
                print(f"    Pattern: {data['pattern']}")
                if data.get('description'):
                    print(f"    Description: {data['description']}")
                if data.get('flags'):
                    print(f"    Flags: {data['flags']}")

        print("\n" + "=" * 70)
        print(f"Total: {len(patterns_to_show)} pattern(s)")
        print("=" * 70 + "\n")

        return list(patterns_to_show.keys())

    def search_patterns(self, query):
        """
        Search for patterns by name or description

        Args:
            query: Search query string

        Returns:
            List of matching pattern names
        """
        query_lower = query.lower()
        matches = []

        for name, data in self.patterns.items():
            if (query_lower in name.lower() or
                query_lower in data.get("description", "").lower() or
                query_lower in data.get("category", "").lower()):
                matches.append(name)

        if matches:
            print_success(f"Found {len(matches)} matching pattern(s):")
            for name in matches:
                data = self.patterns[name]
                print(f"\n  {Fore.GREEN}{name}{Style.RESET_ALL}: {data['pattern']}")
                if data.get('description'):
                    print(f"    {data['description']}")
        else:
            print_info(f"No patterns matching '{query}'")

        return matches

    def export_patterns(self, export_path):
        """
        Export patterns to a file

        Args:
            export_path: Path to export file

        Returns:
            True if successful, False otherwise
        """
        try:
            with open(export_path, 'w') as f:
                json.dump(self.patterns, f, indent=2)
            print_success(f"Patterns exported to {export_path}")
            return True
        except IOError as e:
            print_error(f"Error exporting patterns: {e}")
            return False

    def import_patterns(self, import_path, merge=True):
        """
        Import patterns from a file

        Args:
            import_path: Path to import file
            merge: If True, merge with existing patterns; if False, replace

        Returns:
            True if successful, False otherwise
        """
        try:
            with open(import_path, 'r') as f:
                imported = json.load(f)

            if merge:
                self.patterns.update(imported)
            else:
                self.patterns = imported

            if self._save_library():
                print_success(f"Imported {len(imported)} pattern(s)")
                return True
            return False
        except (IOError, json.JSONDecodeError) as e:
            print_error(f"Error importing patterns: {e}")
            return False


def print_warning(message):
    """Print a warning message"""
    from colorama import Fore, Style
    print(f"{Fore.YELLOW}⚠ {message}{Style.RESET_ALL}")
