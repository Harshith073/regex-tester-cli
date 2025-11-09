"""
Command-line interface for the regex tester
"""

import argparse
import sys
from .tester import RegexTester
from .library import PatternLibrary
from .utils import (
    print_success, print_error, print_info, print_warning,
    get_regex_flags
)
from colorama import Fore, Style


def interactive_mode():
    """Run the regex tester in interactive mode"""
    tester = RegexTester()
    library = PatternLibrary()

    print(f"\n{Fore.CYAN}{'=' * 70}{Style.RESET_ALL}")
    print(f"{Fore.CYAN}  Regex Tester CLI - Interactive Mode{Style.RESET_ALL}")
    print(f"{Fore.CYAN}{'=' * 70}{Style.RESET_ALL}")
    print("\nCommands:")
    print("  pattern <regex>     - Set the regex pattern")
    print("  text <text>         - Set the test text")
    print("  multiline           - Enter multiline text mode (end with Ctrl+D)")
    print("  flags <flags>       - Set regex flags (i=ignorecase, m=multiline, s=dotall, x=verbose)")
    print("  test                - Test the current pattern against the text")
    print("  replace <repl>      - Replace matches with replacement string")
    print("  split               - Split text using pattern as delimiter")
    print("  save <name>         - Save current pattern to library")
    print("  load <name>         - Load pattern from library")
    print("  list                - List all saved patterns")
    print("  search <query>      - Search for patterns in library")
    print("  delete <name>       - Delete a pattern from library")
    print("  clear               - Clear current pattern and text")
    print("  help                - Show this help message")
    print("  quit / exit         - Exit interactive mode")
    print(f"{Fore.CYAN}{'=' * 70}{Style.RESET_ALL}\n")

    current_flags = 0
    current_pattern = None
    current_text = None

    while True:
        try:
            user_input = input(f"{Fore.GREEN}> {Style.RESET_ALL}").strip()

            if not user_input:
                continue

            parts = user_input.split(maxsplit=1)
            command = parts[0].lower()
            args = parts[1] if len(parts) > 1 else ""

            if command in ["quit", "exit"]:
                print_info("Goodbye!")
                break

            elif command == "help":
                print("\nAvailable commands:")
                print("  pattern <regex>     - Set the regex pattern")
                print("  text <text>         - Set the test text")
                print("  multiline           - Enter multiline text mode")
                print("  flags <flags>       - Set flags (i, m, s, x)")
                print("  test                - Test pattern against text")
                print("  replace <repl>      - Replace matches")
                print("  split               - Split text by pattern")
                print("  save <name>         - Save pattern to library")
                print("  load <name>         - Load pattern from library")
                print("  list                - List saved patterns")
                print("  search <query>      - Search patterns")
                print("  delete <name>       - Delete pattern")
                print("  clear               - Clear pattern and text")
                print("  quit / exit         - Exit\n")

            elif command == "pattern":
                if not args:
                    print_error("Usage: pattern <regex>")
                    continue
                current_pattern = args
                if tester.set_pattern(args, current_flags):
                    print_success(f"Pattern set: {args}")

            elif command == "text":
                if not args:
                    print_error("Usage: text <text>")
                    continue
                current_text = args
                tester.set_text(args)
                print_success("Text set")

            elif command == "multiline":
                print_info("Enter text (press Ctrl+D or Ctrl+Z on a new line to finish):")
                lines = []
                try:
                    while True:
                        line = input()
                        lines.append(line)
                except EOFError:
                    current_text = '\n'.join(lines)
                    tester.set_text(current_text)
                    print_success("Multiline text set")

            elif command == "flags":
                if not args:
                    print_error("Usage: flags <flags> (i=ignorecase, m=multiline, s=dotall, x=verbose)")
                    continue
                current_flags = get_regex_flags(args)
                # Re-compile pattern with new flags if pattern exists
                if current_pattern:
                    tester.set_pattern(current_pattern, current_flags)
                print_success(f"Flags set: {args}")

            elif command == "test":
                if not current_pattern:
                    print_error("No pattern set. Use 'pattern <regex>' first")
                    continue
                if current_text is None:
                    print_error("No text set. Use 'text <text>' or 'multiline' first")
                    continue
                tester.test()

            elif command == "replace":
                if not args:
                    print_error("Usage: replace <replacement>")
                    continue
                if not current_pattern:
                    print_error("No pattern set. Use 'pattern <regex>' first")
                    continue
                if current_text is None:
                    print_error("No text set")
                    continue
                tester.replace(args)

            elif command == "split":
                if not current_pattern:
                    print_error("No pattern set. Use 'pattern <regex>' first")
                    continue
                if current_text is None:
                    print_error("No text set")
                    continue
                tester.split()

            elif command == "save":
                if not args:
                    print_error("Usage: save <name>")
                    continue
                if not current_pattern:
                    print_error("No pattern set")
                    continue

                # Get optional description
                print("Description (optional, press Enter to skip):")
                description = input(f"{Fore.GREEN}  > {Style.RESET_ALL}").strip()

                # Get category
                print("Category (default: general):")
                category = input(f"{Fore.GREEN}  > {Style.RESET_ALL}").strip() or "general"

                # Convert flags to string
                flag_str = ""
                if current_flags:
                    import re
                    if current_flags & re.IGNORECASE:
                        flag_str += "i"
                    if current_flags & re.MULTILINE:
                        flag_str += "m"
                    if current_flags & re.DOTALL:
                        flag_str += "s"
                    if current_flags & re.VERBOSE:
                        flag_str += "x"

                library.add_pattern(args, current_pattern, description, flag_str, category)

            elif command == "load":
                if not args:
                    print_error("Usage: load <name>")
                    continue

                pattern_data = library.get_pattern(args)
                if pattern_data:
                    current_pattern = pattern_data["pattern"]
                    flag_str = pattern_data.get("flags", "")
                    current_flags = get_regex_flags(flag_str)

                    tester.set_pattern(current_pattern, current_flags)
                    print_success(f"Loaded pattern '{args}'")
                    print(f"  Pattern: {current_pattern}")
                    if pattern_data.get("description"):
                        print(f"  Description: {pattern_data['description']}")
                    if flag_str:
                        print(f"  Flags: {flag_str}")
                else:
                    print_error(f"Pattern '{args}' not found in library")

            elif command == "list":
                category = args if args else None
                library.list_patterns(category)

            elif command == "search":
                if not args:
                    print_error("Usage: search <query>")
                    continue
                library.search_patterns(args)

            elif command == "delete":
                if not args:
                    print_error("Usage: delete <name>")
                    continue
                library.delete_pattern(args)

            elif command == "clear":
                current_pattern = None
                current_text = None
                current_flags = 0
                tester = RegexTester()
                print_success("Pattern and text cleared")

            else:
                print_error(f"Unknown command: {command}. Type 'help' for available commands.")

        except KeyboardInterrupt:
            print("\n")
            print_info("Use 'quit' or 'exit' to leave interactive mode")
        except Exception as e:
            print_error(f"Error: {e}")


def main():
    """Main entry point for the CLI"""
    parser = argparse.ArgumentParser(
        description="Regex Tester CLI - Test and debug regular expressions offline",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  # Interactive mode
  regex-test -i

  # Quick test
  regex-test -p "\\d+" -t "abc123def456"

  # Test with flags
  regex-test -p "hello" -t "Hello World" -f i

  # Load from library and test
  regex-test -l email -t "test@example.com"

  # List all saved patterns
  regex-test --list

  # Add pattern to library
  regex-test --add email -p "[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\\.[a-zA-Z]{2,}"
        """
    )

    # Mode selection
    parser.add_argument(
        "-i", "--interactive",
        action="store_true",
        help="Run in interactive mode"
    )

    # Pattern and text
    parser.add_argument(
        "-p", "--pattern",
        help="Regex pattern to test"
    )
    parser.add_argument(
        "-t", "--text",
        help="Text to test against"
    )
    parser.add_argument(
        "-f", "--flags",
        default="",
        help="Regex flags (i=ignorecase, m=multiline, s=dotall, x=verbose)"
    )

    # Library operations
    parser.add_argument(
        "-l", "--load",
        metavar="NAME",
        help="Load pattern from library"
    )
    parser.add_argument(
        "--list",
        action="store_true",
        help="List all patterns in library"
    )
    parser.add_argument(
        "--add",
        metavar="NAME",
        help="Add pattern to library (requires -p)"
    )
    parser.add_argument(
        "--delete",
        metavar="NAME",
        help="Delete pattern from library"
    )
    parser.add_argument(
        "--search",
        metavar="QUERY",
        help="Search for patterns in library"
    )
    parser.add_argument(
        "--export",
        metavar="FILE",
        help="Export library to file"
    )
    parser.add_argument(
        "--import",
        metavar="FILE",
        dest="import_file",
        help="Import patterns from file"
    )

    # Operations
    parser.add_argument(
        "--replace",
        metavar="REPLACEMENT",
        help="Replace matches with replacement string"
    )
    parser.add_argument(
        "--split",
        action="store_true",
        help="Split text using pattern as delimiter"
    )

    args = parser.parse_args()

    # Interactive mode
    if args.interactive:
        interactive_mode()
        return

    library = PatternLibrary()

    # Library management operations
    if args.list:
        library.list_patterns()
        return

    if args.search:
        library.search_patterns(args.search)
        return

    if args.delete:
        library.delete_pattern(args.delete)
        return

    if args.export:
        library.export_patterns(args.export)
        return

    if args.import_file:
        library.import_patterns(args.import_file)
        return

    if args.add:
        if not args.pattern:
            print_error("--add requires -p/--pattern")
            sys.exit(1)

        description = input("Description (optional): ").strip()
        category = input("Category (default: general): ").strip() or "general"

        library.add_pattern(args.add, args.pattern, description, args.flags, category)
        return

    # Testing operations
    pattern = None
    if args.load:
        pattern_data = library.get_pattern(args.load)
        if pattern_data:
            pattern = pattern_data["pattern"]
            if not args.flags:
                args.flags = pattern_data.get("flags", "")
            print_info(f"Loaded pattern '{args.load}': {pattern}")
        else:
            print_error(f"Pattern '{args.load}' not found in library")
            sys.exit(1)
    elif args.pattern:
        pattern = args.pattern

    if not pattern and not args.text:
        # No arguments, show help
        parser.print_help()
        return

    if pattern and args.text:
        # Perform test
        tester = RegexTester()
        flags = get_regex_flags(args.flags)

        if not tester.set_pattern(pattern, flags):
            sys.exit(1)

        tester.set_text(args.text)

        if args.replace:
            tester.replace(args.replace)
        elif args.split:
            tester.split()
        else:
            tester.test()
    elif pattern:
        print_error("Pattern specified but no text provided (use -t/--text)")
        sys.exit(1)
    elif args.text:
        print_error("Text specified but no pattern provided (use -p/--pattern or -l/--load)")
        sys.exit(1)


if __name__ == "__main__":
    main()
