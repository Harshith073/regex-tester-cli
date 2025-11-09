# Regex Tester CLI

A powerful command-line tool for testing and debugging regular expressions offline. Built for developers who frequently work with pattern matching and want a lightweight, efficient alternative to online regex testing sites.

## Features

- **Real-time Pattern Matching**: Test regex patterns against text with instant feedback
- **Visual Highlighting**: Matched patterns are highlighted with colors for easy identification
- **Capture Groups Display**: Clear display of capture groups (both numbered and named)
- **Pattern Library**: Store and manage your favorite regex patterns locally
- **Multiple Operations**: Test, replace, and split operations
- **Interactive Mode**: Full-featured interactive shell for regex testing
- **Command-Line Mode**: Quick one-off tests directly from the command line
- **Regex Flags Support**: Full support for case-insensitive, multiline, dotall, and verbose flags
- **Offline Operation**: No internet connection required

## Installation

### From Source

```bash
# Clone the repository
git clone https://github.com/yourusername/regex-tester-cli.git
cd regex-tester-cli

# Install dependencies
pip install -r requirements.txt

# Install the package
pip install -e .
```

### Using pip (after publishing)

```bash
pip install regex-tester-cli
```

## Quick Start

### Interactive Mode

Launch the interactive shell:

```bash
regex-test -i
```

In interactive mode, you can:

```
> pattern \d+                 # Set a regex pattern
> text "abc123def456"         # Set test text
> test                        # Test the pattern
> save number_pattern         # Save to library
> list                        # View all saved patterns
```

### Command-Line Mode

Quick one-off tests:

```bash
# Basic test
regex-test -p "\d+" -t "abc123def456"

# With flags (case-insensitive)
regex-test -p "hello" -t "Hello World" -f i

# Replace operation
regex-test -p "\d+" -t "abc123def" --replace "NUM"

# Split operation
regex-test -p "," -t "a,b,c,d" --split
```

## Usage Guide

### Interactive Commands

| Command | Description | Example |
|---------|-------------|---------|
| `pattern <regex>` | Set the regex pattern | `pattern \d{3}-\d{4}` |
| `text <text>` | Set the test text | `text "Call 555-1234"` |
| `multiline` | Enter multiline text mode | `multiline` |
| `flags <flags>` | Set regex flags | `flags im` |
| `test` | Test pattern against text | `test` |
| `replace <repl>` | Replace matches | `replace XXX` |
| `split` | Split text by pattern | `split` |
| `save <name>` | Save pattern to library | `save phone` |
| `load <name>` | Load pattern from library | `load email` |
| `list` | List all saved patterns | `list` |
| `search <query>` | Search patterns | `search email` |
| `delete <name>` | Delete a pattern | `delete old_pattern` |
| `clear` | Clear pattern and text | `clear` |
| `help` | Show help message | `help` |
| `quit` / `exit` | Exit interactive mode | `quit` |

### Regex Flags

- `i` - Case insensitive matching
- `m` - Multiline mode (^ and $ match line boundaries)
- `s` - Dotall mode (. matches newlines)
- `x` - Verbose mode (allows comments in pattern)

Example:
```bash
regex-test -p "^hello" -t "Hello\nWorld" -f im
```

### Pattern Library

The tool maintains a local library of regex patterns at `~/.regex_patterns.json`.

**Add a pattern:**
```bash
regex-test --add email -p "[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}"
```

**List all patterns:**
```bash
regex-test --list
```

**Use a saved pattern:**
```bash
regex-test -l email -t "contact@example.com"
```

**Search for patterns:**
```bash
regex-test --search "email"
```

**Export/Import patterns:**
```bash
# Export to file
regex-test --export my_patterns.json

# Import from file
regex-test --import my_patterns.json
```

## Examples

### Example 1: Email Validation

```bash
# Interactive mode
regex-test -i

> pattern [a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}
> text "Contact us at support@example.com or sales@company.org"
> test
```

Output will highlight the email addresses and show capture groups.

### Example 2: Phone Number Extraction

```bash
regex-test -p "\(?\d{3}\)?[-.\s]?\d{3}[-.\s]?\d{4}" -t "Call 555-123-4567 or (555) 987-6543"
```

### Example 3: URL Parsing with Named Groups

```bash
regex-test -p "(?P<protocol>https?):\/\/(?P<domain>[^\/]+)(?P<path>\/.*)?"-t "https://example.com/path/to/page"
```

### Example 4: Log File Parsing

```bash
# Save a pattern for log parsing
regex-test --add log_entry -p "^\[(?P<timestamp>.*?)\] (?P<level>\w+): (?P<message>.*)$"

# Use it to parse logs
regex-test -l log_entry -t "[2024-01-15 10:30:45] ERROR: Connection timeout"
```

### Example 5: Text Replacement

```bash
# Replace all digits with 'X'
regex-test -p "\d" -t "Secret code: 12345" --replace "X"

# Replace with capture groups
regex-test -p "(\w+)@(\w+)" -t "user@domain" --replace "\2@\1"
```

### Example 6: Text Splitting

```bash
# Split by commas
regex-test -p ",\s*" -t "apple, banana, cherry, date" --split

# Split by multiple delimiters
regex-test -p "[,;]" -t "a,b;c,d" --split
```

## Pattern Library Organization

Patterns are organized by categories. When saving a pattern, you can specify a category:

```
> save email_validator
Description: Validates email addresses
Category: validation
```

List patterns by category:
```
> list validation
```

## Output Format

When testing a pattern, the tool displays:

1. **Pattern Information**: The regex pattern and active flags
2. **Highlighted Text**: Original text with matches highlighted in green
3. **Match Details**: For each match:
   - Full match text
   - Position in the original text
   - Numbered capture groups
   - Named capture groups (if any)

Example output:
```
============================================================
Pattern: (\w+)@(\w+\.\w+)
Flags: None
============================================================
✓ Found 1 match(es)

Highlighted text:
Contact user@example.com for help

=== Match 1 ===
Full match: 'user@example.com'
Position: 8-24

Capture Groups:
  Group 1: 'user'
  Group 2: 'example.com'
============================================================
```

## Tips and Best Practices

1. **Use the Library**: Save commonly used patterns to avoid retyping them
2. **Test Incrementally**: Build complex patterns step by step in interactive mode
3. **Use Named Groups**: Named capture groups make patterns more readable
4. **Leverage Flags**: Use flags like `i` for case-insensitive matching
5. **Multiline Text**: Use the `multiline` command for testing against larger texts
6. **Export Patterns**: Share pattern collections with your team using export/import

## Common Regex Patterns

Here are some useful patterns to get you started:

| Pattern | Description |
|---------|-------------|
| `^\d{3}-\d{2}-\d{4}$` | SSN format (XXX-XX-XXXX) |
| `^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$` | Email address |
| `^https?:\/\/(www\.)?[-a-zA-Z0-9@:%._\+~#=]{1,256}\.[a-zA-Z0-9()]{1,6}\b` | URL |
| `^(?=.*[A-Z])(?=.*[a-z])(?=.*\d)(?=.*[@$!%*?&])[A-Za-z\d@$!%*?&]{8,}$` | Strong password |
| `^\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3}$` | IPv4 address |
| `^#?([a-fA-F0-9]{6}|[a-fA-F0-9]{3})$` | Hex color code |
| `^\+?[\d\s\-\(\)]+$` | Phone number (flexible) |
| `^\d{4}-\d{2}-\d{2}$` | Date (YYYY-MM-DD) |

## Requirements

- Python 3.7 or higher
- colorama (for colored terminal output)

## License

MIT License - See LICENSE file for details

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## Support

If you encounter any issues or have questions:
1. Check the examples above
2. Use the `help` command in interactive mode
3. Open an issue on GitHub

## Roadmap

- [ ] Add support for regex substitution with functions
- [ ] Performance benchmarking mode
- [ ] Regex pattern validator and optimizer
- [ ] Export test results to file
- [ ] Syntax highlighting for regex patterns
- [ ] Pattern templates and wizards

---

**Happy Pattern Matching! 🎯**
