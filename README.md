# Markdown to Speech-Friendly Text Converter

A Python tool that converts Markdown files into plain text optimized for text-to-speech (TTS) software.

## Problem

Markdown syntax is difficult for screen readers and TTS applications to interpret:
- `**bold**` reads as "asterisk asterisk bold asterisk asterisk"
- `[link](url)` reads as "left bracket link right bracket left parenthesis..."

## Solution

This converter transforms Markdown into natural, speakable text:
- `**bold**` becomes "Start bold. bold. End bold."
- `[link](https://example.com)` becomes "Link off example dot com."

## Requirements

- Python 3.6+

## Usage

### Single File
```bash
python3 converter.py myfile.md
```
Creates `myfile.txt` in the same directory.

### Batch Mode
```bash
python3 converter.py --batch
```
- Place `.md` files in `input/`
- Converted `.txt` files go to `output/`
- Processed `.md` files move to `completed/`

### Options
```
--batch      Process all .md files in input/
--dry-run    Preview batch processing without converting
--clean      Remove markdown artifacts for clean text output
--simple     Strip markdown entirely, keep parentheses removal for speech readers
--help       Show help message
```

## Conversion Rules

| Markdown | Speech Output |
|----------|---------------|
| `# Title` | Title. Title. |
| `## Header` | Header two. Header. |
| `**bold**` | Start bold. bold. End bold. |
| `*italic*` | Start italics. italic. End italics. |
| `- item` | Start bulleted list. Item. item. End bulleted list. |
| `1. item` | Start numbered list. One. item. End numbered list. |
| `[text](url)` | Link off domain dot com. |
| `![alt](url)` | Image. alt. |
| `` `code` `` | Inline code omitted. |
| ` ``` ` | Code block omitted. |
| `> quote` | Start quotation. quote. End quotation. |
| `---` | Section break. |
| Tables | Table omitted. |

## Directory Structure

```
markdown-speech-converter/
├── converter.py      # Main conversion script
├── input/            # Place .md files here for batch mode
├── output/           # Converted .txt files
├── completed/        # Processed .md files
├── requirements.txt  # Dependencies (standard library only)
└── LICENSE           # MIT License
```

## License

MIT License
