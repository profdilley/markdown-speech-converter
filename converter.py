#!/usr/bin/env python3
"""
Markdown to Speech-Friendly Text Converter

Converts Markdown (.md) files into text-to-speech-friendly plain text (.txt) files.
Supports single file mode and batch processing mode.
"""

import argparse
import os
import re
import shutil
import sys
from pathlib import Path
from urllib.parse import urlparse


# Number words for numbered lists
NUMBER_WORDS = [
    "One", "Two", "Three", "Four", "Five", "Six", "Seven", "Eight", "Nine", "Ten",
    "Eleven", "Twelve", "Thirteen", "Fourteen", "Fifteen", "Sixteen", "Seventeen",
    "Eighteen", "Nineteen", "Twenty", "Twenty-one", "Twenty-two", "Twenty-three",
    "Twenty-four", "Twenty-five", "Twenty-six", "Twenty-seven", "Twenty-eight",
    "Twenty-nine", "Thirty", "Thirty-one", "Thirty-two", "Thirty-three", "Thirty-four",
    "Thirty-five", "Thirty-six", "Thirty-seven", "Thirty-eight", "Thirty-nine", "Forty",
    "Forty-one", "Forty-two", "Forty-three", "Forty-four", "Forty-five", "Forty-six",
    "Forty-seven", "Forty-eight", "Forty-nine", "Fifty", "Fifty-one", "Fifty-two",
    "Fifty-three", "Fifty-four", "Fifty-five", "Fifty-six", "Fifty-seven", "Fifty-eight",
    "Fifty-nine", "Sixty", "Sixty-one", "Sixty-two", "Sixty-three", "Sixty-four",
    "Sixty-five", "Sixty-six", "Sixty-seven", "Sixty-eight", "Sixty-nine", "Seventy",
    "Seventy-one", "Seventy-two", "Seventy-three", "Seventy-four", "Seventy-five",
    "Seventy-six", "Seventy-seven", "Seventy-eight", "Seventy-nine", "Eighty",
    "Eighty-one", "Eighty-two", "Eighty-three", "Eighty-four", "Eighty-five",
    "Eighty-six", "Eighty-seven", "Eighty-eight", "Eighty-nine", "Ninety",
    "Ninety-one", "Ninety-two", "Ninety-three", "Ninety-four", "Ninety-five",
    "Ninety-six", "Ninety-seven", "Ninety-eight", "Ninety-nine", "One hundred"
]


def get_number_word(n):
    """Convert a number to its English word equivalent."""
    if 1 <= n <= len(NUMBER_WORDS):
        return NUMBER_WORDS[n - 1]
    return str(n)


def extract_domain(url):
    """Extract the top-level domain from a URL."""
    try:
        parsed = urlparse(url)
        hostname = parsed.hostname or parsed.path
        if hostname:
            # Remove www. prefix if present
            hostname = hostname.lstrip('www.')
            # Split into parts
            parts = hostname.split('.')
            if len(parts) >= 2:
                domain = parts[-2]
                tld = parts[-1]
                return domain, tld
    except Exception:
        pass
    return None, None


def convert_markdown_to_speech(markdown_content, clean=False, simple=False):
    """
    Convert markdown content to speech-friendly plain text.

    Args:
        markdown_content: String containing markdown text
        clean: If True, remove markdown artifacts for clean text-only output
        simple: If True, strip markdown formatting entirely (keeps parentheses removal)

    Returns:
        String containing speech-friendly plain text
    """
    text = markdown_content
    lines = text.split('\n')
    result_lines = []

    # Track state for multi-line elements
    in_code_block = False
    in_table = False
    title_found = False
    yaml_frontmatter = False
    yaml_content = []

    # First pass: Handle YAML frontmatter and extract title
    i = 0
    processed_lines = []

    while i < len(lines):
        line = lines[i]

        # Check for YAML frontmatter at the start
        if i == 0 and line.strip() == '---':
            yaml_frontmatter = True
            i += 1
            while i < len(lines) and lines[i].strip() != '---':
                yaml_content.append(lines[i])
                i += 1
            i += 1  # Skip closing ---

            # Extract title from YAML
            for yaml_line in yaml_content:
                if yaml_line.strip().startswith('title:'):
                    title_text = yaml_line.split(':', 1)[1].strip().strip('"\'')
                    if title_text:
                        if simple:
                            processed_lines.append(title_text)
                        else:
                            processed_lines.append(f"Title. {title_text}.")
                        title_found = True
                    break
            continue

        processed_lines.append(line)
        i += 1

    lines = processed_lines

    # Second pass: Process markdown elements
    i = 0
    while i < len(lines):
        line = lines[i]

        # Handle code blocks (fenced)
        if line.strip().startswith('```'):
            if not in_code_block:
                in_code_block = True
                if not simple:
                    result_lines.append("Code block omitted.")
            else:
                in_code_block = False
            i += 1
            continue

        if in_code_block:
            i += 1
            continue

        # Handle indented code blocks (4 spaces or tab)
        if line.startswith('    ') or line.startswith('\t'):
            if not simple:
                # Check if previous non-empty line was also code or if this is a standalone code block
                prev_non_empty = None
                for j in range(len(result_lines) - 1, -1, -1):
                    if result_lines[j].strip():
                        prev_non_empty = result_lines[j]
                        break

                if prev_non_empty != "Code block omitted.":
                    result_lines.append("Code block omitted.")
            i += 1
            continue

        # Handle tables
        if '|' in line and line.strip().startswith('|'):
            if not in_table:
                in_table = True
                if not simple:
                    result_lines.append("Table omitted.")
            i += 1
            continue
        else:
            in_table = False

        # Handle horizontal rules
        stripped = line.strip()
        if stripped and len(stripped) >= 3:
            if all(c == '-' for c in stripped) or all(c == '*' for c in stripped) or all(c == '_' for c in stripped):
                if stripped.count('-') >= 3 or stripped.count('*') >= 3 or stripped.count('_') >= 3:
                    if not simple:
                        result_lines.append("Section break.")
                    i += 1
                    continue

        # Handle headers
        header_match = re.match(r'^(#{1,6})\s+(.+)$', line)
        if header_match:
            level = len(header_match.group(1))
            header_text = header_match.group(2).strip()

            if simple:
                result_lines.append(process_inline_markdown(header_text, clean=clean, simple=simple))
                if not title_found and level == 1:
                    title_found = True
            else:
                # Check if this is the first header and could be the title
                if not title_found and level == 1:
                    result_lines.append(f"Title. {process_inline_markdown(header_text, clean=clean, simple=simple)}.")
                    title_found = True
                else:
                    level_words = ["one", "two", "three", "four", "five", "six"]
                    result_lines.append(f"Header {level_words[level-1]}. {process_inline_markdown(header_text, clean=clean, simple=simple)}.")
            i += 1
            continue

        # Handle blockquotes
        if line.strip().startswith('>'):
            quote_text = line.strip()[1:].strip()
            if simple:
                result_lines.append(process_inline_markdown(quote_text, clean=clean, simple=simple))
            else:
                result_lines.append(f"Start quotation. {process_inline_markdown(quote_text, clean=clean, simple=simple)}. End quotation.")
            i += 1
            continue

        # Handle task lists
        task_match = re.match(r'^\s*[-*]\s*\[([ xX])\]\s+(.+)$', line)
        if task_match:
            # Collect all task items
            task_items = []
            while i < len(lines):
                task_match = re.match(r'^\s*[-*]\s*\[([ xX])\]\s+(.+)$', lines[i])
                if task_match:
                    checked = task_match.group(1).lower() == 'x'
                    item_text = task_match.group(2).strip()
                    task_items.append((checked, item_text))
                    i += 1
                else:
                    break

            if simple:
                for checked, item_text in task_items:
                    result_lines.append(process_inline_markdown(item_text, clean=clean, simple=simple))
            else:
                result_lines.append("Start task list.")
                for checked, item_text in task_items:
                    status = "Checked" if checked else "Unchecked"
                    result_lines.append(f"{status}. {process_inline_markdown(item_text, clean=clean, simple=simple)}.")
                result_lines.append("End task list.")
            continue

        # Handle unordered lists
        unordered_match = re.match(r'^\s*[-*+]\s+(.+)$', line)
        if unordered_match:
            # Collect all list items
            list_items = []
            while i < len(lines):
                item_match = re.match(r'^\s*[-*+]\s+(.+)$', lines[i])
                if item_match:
                    list_items.append(item_match.group(1).strip())
                    i += 1
                elif lines[i].strip() == '':
                    # Check if next non-empty line is still a list item
                    next_i = i + 1
                    while next_i < len(lines) and lines[next_i].strip() == '':
                        next_i += 1
                    if next_i < len(lines) and re.match(r'^\s*[-*+]\s+', lines[next_i]):
                        i += 1
                    else:
                        break
                else:
                    break

            if simple:
                for item_text in list_items:
                    result_lines.append(process_inline_markdown(item_text, clean=clean, simple=simple))
            else:
                result_lines.append("Start bulleted list.")
                for item_text in list_items:
                    result_lines.append(f"Item. {process_inline_markdown(item_text, clean=clean, simple=simple)}.")
                result_lines.append("End bulleted list.")
            continue

        # Handle numbered lists
        numbered_match = re.match(r'^\s*\d+[.)]\s+(.+)$', line)
        if numbered_match:
            # Collect all numbered items
            list_items = []
            while i < len(lines):
                item_match = re.match(r'^\s*\d+[.)]\s+(.+)$', lines[i])
                if item_match:
                    list_items.append(item_match.group(1).strip())
                    i += 1
                elif lines[i].strip() == '':
                    # Check if next non-empty line is still a list item
                    next_i = i + 1
                    while next_i < len(lines) and lines[next_i].strip() == '':
                        next_i += 1
                    if next_i < len(lines) and re.match(r'^\s*\d+[.)]\s+', lines[next_i]):
                        i += 1
                    else:
                        break
                else:
                    break

            if simple:
                for item_text in list_items:
                    result_lines.append(process_inline_markdown(item_text, clean=clean, simple=simple))
            else:
                result_lines.append("Start numbered list.")
                for idx, item_text in enumerate(list_items, 1):
                    result_lines.append(f"{get_number_word(idx)}. {process_inline_markdown(item_text, clean=clean, simple=simple)}.")
                result_lines.append("End numbered list.")
            continue

        # Handle footnote definitions
        footnote_match = re.match(r'^\[\^(\w+)\]:\s*(.+)$', line)
        if footnote_match:
            footnote_text = footnote_match.group(2).strip()
            if simple:
                result_lines.append(process_inline_markdown(footnote_text, clean=clean, simple=simple))
            else:
                result_lines.append(f"Footnote. {process_inline_markdown(footnote_text, clean=clean, simple=simple)}.")
            i += 1
            continue

        # Regular paragraph or empty line
        processed_line = process_inline_markdown(line, clean=clean, simple=simple)
        result_lines.append(processed_line)
        i += 1

    # Join lines and collapse multiple blank lines
    result = '\n'.join(result_lines)
    result = re.sub(r'\n{3,}', '\n\n', result)

    # Strip any remaining markdown characters that might have been missed
    result = re.sub(r'[`*_~]', '', result)

    return result.strip()


def process_inline_markdown(text, clean=False, simple=False):
    """
    Process inline markdown elements (bold, italic, links, etc.)

    Args:
        text: String containing inline markdown
        clean: If True, remove markdown artifacts for clean text-only output
        simple: If True, strip markdown formatting entirely (keeps parentheses removal)

    Returns:
        String with inline markdown converted to speech-friendly text
    """
    # Handle images first (before links since they have similar syntax)
    # ![alt](url) - only output if alt text exists
    if clean or simple:
        # Clean/simple mode: extract alt text only
        text = re.sub(r'!\[([^\]]*)\]\([^)]+\)', r'\1', text)
    else:
        # Speech mode: use existing behavior
        def replace_image(match):
            alt_text = match.group(1).strip()
            if alt_text:
                return f"Image. {alt_text}."
            return ""
        text = re.sub(r'!\[([^\]]*)\]\([^)]+\)', replace_image, text)

    # Handle links [text](url)
    if clean or simple:
        # Clean/simple mode: extract link text only
        text = re.sub(r'\[([^\]]+)\]\([^)]+\)', r'\1', text)
    else:
        # Speech mode: use existing behavior
        def replace_link(match):
            link_text = match.group(1).strip()
            url = match.group(2).strip()
            domain, tld = extract_domain(url)
            if domain and tld:
                return f"Link off {domain} dot {tld}."
            return f"Link. {link_text}."
        text = re.sub(r'\[([^\]]+)\]\(([^)]+)\)', replace_link, text)

    # Handle footnote references [^1]
    if clean or simple:
        # Clean/simple mode: remove footnote references entirely
        text = re.sub(r'\[\^(\w+)\]', '', text)
    else:
        # Speech mode: use existing behavior
        text = re.sub(r'\[\^(\w+)\]', r'Footnote.', text)

    # Handle inline code (before other formatting to avoid conflicts)
    if clean or simple:
        # Clean/simple mode: preserve code content, remove backticks
        text = re.sub(r'`([^`]+)`', r'\1', text)
    else:
        # Speech mode: use existing behavior
        text = re.sub(r'`[^`]+`', 'Inline code omitted.', text)

    # Handle strikethrough ~~text~~
    if clean or simple:
        # Clean/simple mode: remove speech markers, keep content
        text = re.sub(r'~~([^~]+)~~', r'\1', text)
    else:
        # Speech mode: use existing behavior
        text = re.sub(r'~~([^~]+)~~', r'Start strikethrough. \1. End strikethrough.', text)

    # Handle bold **text** or __text__
    if simple:
        # Simple mode: just extract text
        text = re.sub(r'\*\*([^*]+)\*\*', r'\1', text)
        text = re.sub(r'__([^_]+)__', r'\1', text)
    else:
        text = re.sub(r'\*\*([^*]+)\*\*', r'Start bold. \1. End bold.', text)
        text = re.sub(r'__([^_]+)__', r'Start bold. \1. End bold.', text)

    # Handle italic *text* or _text_ (but not inside words)
    if simple:
        # Simple mode: just extract text
        text = re.sub(r'(?<!\w)\*([^*]+)\*(?!\w)', r'\1', text)
        text = re.sub(r'(?<!\w)_([^_]+)_(?!\w)', r'\1', text)
    else:
        text = re.sub(r'(?<!\w)\*([^*]+)\*(?!\w)', r'Start italics. \1. End italics.', text)
        text = re.sub(r'(?<!\w)_([^_]+)_(?!\w)', r'Start italics. \1. End italics.', text)

    # Handle parentheses
    if clean or simple:
        # Clean/simple mode: remove parentheses and their content entirely
        text = re.sub(r'\([^)]*\)', '', text)
    else:
        # Speech mode: convert to speech-friendly format
        text = text.replace("(", " open parenthesis ")
        text = text.replace(")", " close parenthesis ")
    
    # Clean up any double spaces that resulted
    while "  " in text:
        text = text.replace("  ", " ")

    return text

def process_single_file(input_path, output_path=None, clean=False, simple=False):
    """
    Process a single markdown file and convert it to speech-friendly text.

    Args:
        input_path: Path to the input .md file
        output_path: Optional path for the output .txt file (defaults to same name with .txt extension)
        clean: If True, remove markdown artifacts for clean text-only output
        simple: If True, strip markdown formatting entirely (keeps parentheses removal)

    Returns:
        Tuple of (success: bool, message: str)
    """
    input_path = Path(input_path)

    if not input_path.exists():
        return False, f"Error: File not found: {input_path}"

    if not input_path.suffix.lower() == '.md':
        return False, f"Error: File must have .md extension: {input_path}"

    if output_path is None:
        output_path = input_path.with_suffix('.txt')
    else:
        output_path = Path(output_path)

    try:
        # Read the markdown file
        with open(input_path, 'r', encoding='utf-8') as f:
            markdown_content = f.read()

        # Convert to speech-friendly text
        speech_text = convert_markdown_to_speech(markdown_content, clean=clean, simple=simple)

        # Write the output file
        with open(output_path, 'w', encoding='utf-8') as f:
            f.write(speech_text)

        return True, f"Successfully converted: {input_path} -> {output_path}"

    except Exception as e:
        return False, f"Error processing {input_path}: {str(e)}"


def process_batch(input_dir, output_dir, completed_dir, dry_run=False, clean=False, simple=False):
    """
    Process all markdown files in input_dir.

    Args:
        input_dir: Directory containing .md files to process
        output_dir: Directory for output .txt files
        completed_dir: Directory to move successfully processed .md files
        dry_run: If True, only show what would be processed without actually processing
        clean: If True, remove markdown artifacts for clean text-only output
        simple: If True, strip markdown formatting entirely (keeps parentheses removal)

    Returns:
        Tuple of (processed_count: int, error_count: int, errors: list)
    """
    input_dir = Path(input_dir)
    output_dir = Path(output_dir)
    completed_dir = Path(completed_dir)

    # Ensure directories exist
    for directory in [input_dir, output_dir, completed_dir]:
        directory.mkdir(parents=True, exist_ok=True)

    # Find all .md files
    md_files = list(input_dir.glob('*.md'))

    if not md_files:
        print("No .md files found in input directory.")
        return 0, 0, []

    if dry_run:
        print("DRY RUN - No files will be processed.\n")
        print("Files that would be processed:")
        for md_file in md_files:
            output_file = output_dir / md_file.with_suffix('.txt').name
            print(f"  {md_file} -> {output_file}")
            print(f"  (would move {md_file} to {completed_dir / md_file.name})")
        print(f"\nTotal: {len(md_files)} file(s) would be processed.")
        return len(md_files), 0, []

    processed_count = 0
    error_count = 0
    errors = []

    for md_file in md_files:
        output_file = output_dir / md_file.with_suffix('.txt').name

        success, message = process_single_file(md_file, output_file, clean=clean, simple=simple)
        print(message)

        if success:
            # Move the processed file to completed directory
            try:
                completed_path = completed_dir / md_file.name
                shutil.move(str(md_file), str(completed_path))
                print(f"  Moved to: {completed_path}")
                processed_count += 1
            except Exception as e:
                error_msg = f"Error moving {md_file} to completed: {str(e)}"
                print(f"  {error_msg}")
                errors.append(error_msg)
                error_count += 1
        else:
            error_count += 1
            errors.append(message)

    return processed_count, error_count, errors


def main():
    """Main entry point for the converter."""
    parser = argparse.ArgumentParser(
        description='Convert Markdown files to speech-friendly plain text.',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  %(prog)s myfile.md          Convert a single file (creates myfile.txt)
  %(prog)s --batch            Process all .md files in input/ directory
  %(prog)s --batch --dry-run  Preview what batch mode would process

Single file mode:
  Converts the specified .md file to a .txt file in the same directory.

Batch mode:
  Processes all .md files in the input/ directory.
  Output .txt files are written to the output/ directory.
  Successfully processed .md files are moved to the completed/ directory.
        """
    )

    parser.add_argument(
        'file',
        nargs='?',
        help='Markdown file to convert (single file mode)'
    )

    parser.add_argument(
        '--batch',
        action='store_true',
        help='Process all .md files in the input/ directory'
    )

    parser.add_argument(
        '--dry-run',
        action='store_true',
        help='Show what would be processed without actually processing (batch mode only)'
    )

    parser.add_argument(
        '--clean',
        action='store_true',
        help='Remove markdown artifacts for clean text-only output'
    )

    parser.add_argument(
        '--simple',
        action='store_true',
        help='Strip markdown formatting entirely (retains parentheses removal for speech readers)'
    )

    args = parser.parse_args()

    # Determine the script's directory for batch mode paths
    script_dir = Path(__file__).parent.resolve()

    if args.batch:
        # Batch mode
        input_dir = script_dir / 'input'
        output_dir = script_dir / 'output'
        completed_dir = script_dir / 'completed'

        print("=" * 60)
        print("Markdown to Speech-Friendly Text Converter - Batch Mode")
        print("=" * 60)
        print(f"Input directory:     {input_dir}")
        print(f"Output directory:    {output_dir}")
        print(f"Completed directory: {completed_dir}")
        print("-" * 60)

        processed, errors_count, error_list = process_batch(
            input_dir, output_dir, completed_dir, dry_run=args.dry_run, clean=args.clean, simple=args.simple
        )

        if not args.dry_run:
            print("-" * 60)
            print("SUMMARY")
            print(f"  Files processed successfully: {processed}")
            print(f"  Errors encountered: {errors_count}")

            if error_list:
                print("\nErrors:")
                for error in error_list:
                    print(f"  - {error}")

    elif args.file:
        # Single file mode
        success, message = process_single_file(args.file, clean=args.clean, simple=args.simple)
        print(message)
        sys.exit(0 if success else 1)

    else:
        # No arguments provided
        parser.print_help()
        sys.exit(1)


if __name__ == '__main__':
    main()
