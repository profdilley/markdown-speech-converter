# Markdown to Speech-Friendly Text Converter

![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)
![Python Version](https://img.shields.io/badge/python-3.6%2B-blue.svg)
![Platform](https://img.shields.io/badge/platform-Windows%20%7C%20macOS%20%7C%20Linux-lightgrey.svg)

---

## Table of Contents

- [Overview and Rationale](#overview-and-rationale)
  - [The Problem](#the-problem)
  - [The Solution](#the-solution)
  - [Who Is This For?](#who-is-this-for)
- [Features](#features)
- [Prerequisites](#prerequisites)
  - [What is Python?](#what-is-python)
  - [How to Check if Python is Installed](#how-to-check-if-python-is-installed)
  - [Installing Python](#installing-python)
  - [What is a Terminal/Command Line?](#what-is-a-terminalcommand-line)
  - [How to Open the Terminal](#how-to-open-the-terminal)
- [Installation (Step by Step)](#installation-step-by-step)
  - [Step 1: Clone the Repository](#step-1-clone-the-repository)
  - [Step 2: Navigate to the Project Directory](#step-2-navigate-to-the-project-directory)
  - [Step 3: Install Dependencies](#step-3-install-dependencies)
- [Usage](#usage)
  - [Single File Mode](#single-file-mode)
  - [Batch Mode](#batch-mode)
  - [Dry Run Mode](#dry-run-mode)
  - [Help Flag](#help-flag)
  - [Example: Input and Output Side by Side](#example-input-and-output-side-by-side)
- [Directory Structure](#directory-structure)
- [How It Works (Technical Explanation)](#how-it-works-technical-explanation)
  - [Conversion Process Overview](#conversion-process-overview)
  - [Complete Conversion Rules Table](#complete-conversion-rules-table)
- [Customization](#customization)
- [Troubleshooting / FAQ](#troubleshooting--faq)
- [Contributing](#contributing)
- [License](#license)
- [Acknowledgments / Contact](#acknowledgments--contact)
- [Changelog](#changelog)

---

## Overview and Rationale

### The Problem

Markdown is a fantastic format for writing documents. It's simple, clean, and widely supported. However, there's one big issue: **Markdown files are terrible for text-to-speech (TTS) software.**

When you use a screen reader or TTS application to read a Markdown file, here's what happens:

- `**bold text**` gets read as: *"asterisk asterisk bold text asterisk asterisk"*
- `# Header` gets read as: *"hash Header"*
- `[Click here](https://example.com)` gets read as: *"left bracket Click here right bracket left parenthesis h t t p s colon slash slash example dot com right parenthesis"*

This makes Markdown documents nearly impossible to understand when listening to them!

### The Solution

This tool converts Markdown files into **speech-friendly plain text** files. Instead of reading raw Markdown syntax, TTS software will read natural, understandable descriptions:

- `**bold text**` becomes: *"Start boldface font. bold text. End boldface font."*
- `# Header` becomes: *"Header one. Header."*
- `[Click here](https://example.com)` becomes: *"Link off example dot com."*

**Why plain text instead of PDF or DOCX?**

- Plain text files are tiny (just a few kilobytes)
- They work with every TTS application
- They load instantly on any device
- They don't require special software to open
- They're easy to edit if needed

### Who Is This For?

This tool is designed for:

- **People who use text-to-speech software** to consume content
- **Visually impaired users** who rely on screen readers
- **Anyone who wants to listen to their notes** while commuting, exercising, or multitasking
- **Content creators** who want to make their Markdown documentation accessible
- **Students and professionals** who take notes in Markdown and want to review them hands-free

---

## Features

Here's what this converter can do:

| Feature | Description |
|---------|-------------|
| **Single File Mode** | Convert one Markdown file at a time with a simple command |
| **Batch Mode** | Process multiple Markdown files at once from a folder |
| **Automatic File Organization** | Successfully processed files are moved to a "completed" folder |
| **Dry Run Mode** | Preview what would happen without actually converting anything |
| **Comprehensive Markdown Support** | Handles headers, bold, italic, lists, links, images, code blocks, tables, and more |
| **Smart Link Handling** | Extracts and reads domain names naturally (e.g., "amazon dot com") |
| **Paragraph Preservation** | Keeps your document structure intact with appropriate spacing |
| **Error Handling** | Gracefully handles malformed Markdown without crashing |
| **Cross-Platform** | Works on Windows, macOS, and Linux |
| **No External Dependencies** | Uses only Python's built-in libraries |

---

## Prerequisites

Before you can use this tool, you need to have **Python** installed on your computer. Don't worry if you've never done this before—we'll walk you through everything!

### What is Python?

Python is a programming language. Think of it like a translator that can understand instructions written in a specific way and then execute them on your computer. This converter tool is written in Python, so you need Python installed to run it.

Python is:
- **Free** to download and use
- **Safe** - it's used by millions of people and major companies worldwide
- **Easy to install** - just follow the steps below!

### How to Check if Python is Installed

You might already have Python on your computer! Let's check:

1. Open your terminal/command line (see below for how to do this)
2. Type the following command and press Enter:
   ```
   python --version
   ```
3. If you see something like `Python 3.9.7`, you have Python installed!
4. If you get an error, try this instead:
   ```
   python3 --version
   ```
5. If both commands give errors, you need to install Python.

**You need Python version 3.6 or higher** for this tool to work.

### Installing Python

If you don't have Python, here's how to get it:

**Windows:**
1. Go to [python.org/downloads](https://www.python.org/downloads/)
2. Click the big yellow "Download Python" button
3. Run the downloaded file
4. **IMPORTANT:** Check the box that says "Add Python to PATH" before clicking Install
5. Click "Install Now"

**macOS:**
1. Go to [python.org/downloads](https://www.python.org/downloads/)
2. Click the big yellow "Download Python" button
3. Run the downloaded .pkg file
4. Follow the installation wizard

*Alternative for macOS:* If you have Homebrew installed, you can run:
```
brew install python3
```

**Linux (Ubuntu/Debian):**
```
sudo apt update
sudo apt install python3
```

**Linux (Fedora):**
```
sudo dnf install python3
```

### What is a Terminal/Command Line?

The terminal (also called "command line," "command prompt," or "shell") is a text-based way to interact with your computer. Instead of clicking on icons, you type commands.

Think of it like texting with your computer—you type a message (command), press Enter, and your computer responds!

### How to Open the Terminal

**Windows:**
- Press the Windows key on your keyboard
- Type `cmd` or `Command Prompt`
- Click on "Command Prompt" when it appears
- *Alternative:* Press `Windows + R`, type `cmd`, press Enter

**macOS:**
- Press `Command + Space` to open Spotlight
- Type `Terminal`
- Press Enter or click on "Terminal" when it appears
- *Alternative:* Go to Applications → Utilities → Terminal

**Linux:**
- Press `Ctrl + Alt + T` (works on most distributions)
- *Alternative:* Look for "Terminal" in your applications menu

---

## Installation (Step by Step)

Now let's get the converter onto your computer!

### Step 1: Clone the Repository

**What does "cloning a repository" mean?**

A "repository" (or "repo") is like a folder that contains all the files for a project, stored online (in this case, on GitHub). "Cloning" means making a copy of that folder on your own computer.

**How to clone:**

1. Open your terminal
2. Navigate to where you want to put the project (for example, your Documents folder):
   ```
   cd ~/Documents
   ```
3. Run this command:
   ```
   git clone https://github.com/YOUR_USERNAME/markdown-speech-converter.git
   ```
   *(Replace `YOUR_USERNAME` with the actual GitHub username where the repo is hosted)*

**What does this command do?**

- `git clone` tells your computer to download a copy of the repository
- The URL points to where the repository is stored online
- After running this, you'll have a new folder called `markdown-speech-converter` containing all the project files

**Don't have Git installed?**

If you get an error saying `git` is not recognized:
- **Windows:** Download Git from [git-scm.com](https://git-scm.com/download/win)
- **macOS:** Run `xcode-select --install` in Terminal
- **Linux:** Run `sudo apt install git` (Ubuntu/Debian) or `sudo dnf install git` (Fedora)

**Alternative without Git:**

You can also download the repository as a ZIP file:
1. Go to the repository page on GitHub
2. Click the green "Code" button
3. Click "Download ZIP"
4. Extract the ZIP file to your desired location

### Step 2: Navigate to the Project Directory

**What does "changing directory" mean?**

When you use the terminal, you're always "in" a specific folder (called a "directory"). To work with the converter, you need to move into its folder.

**How to navigate:**

Run this command:
```
cd markdown-speech-converter
```

**What does this command do?**

- `cd` stands for "change directory"
- `markdown-speech-converter` is the name of the folder we want to enter
- After running this, any commands you type will be executed inside this folder

**How to verify you're in the right place:**

- **Windows:** Type `dir` and press Enter—you should see files like `converter.py` and `README.md`
- **macOS/Linux:** Type `ls` and press Enter—you should see the same files

### Step 3: Install Dependencies

**What are dependencies?**

Dependencies are other pieces of software that a program needs to work. Think of them like ingredients in a recipe—you need all the ingredients before you can make the dish!

**How to install dependencies:**

Run this command:
```
pip install -r requirements.txt
```

Or if that doesn't work:
```
pip3 install -r requirements.txt
```

**What does this command do?**

- `pip` is Python's package installer (it downloads and installs Python libraries)
- `install` tells pip to install something
- `-r requirements.txt` tells pip to read the list of things to install from the `requirements.txt` file

**Good news!** This particular project uses only Python's built-in libraries, so the `requirements.txt` file is mostly just comments. The `pip install` command won't actually need to download anything. However, running it is still good practice and ensures your environment is set up correctly.

---

## Usage

### Single File Mode

This is the simplest way to use the converter—convert one file at a time.

**Command:**
```
python converter.py myfile.md
```

Or on some systems:
```
python3 converter.py myfile.md
```

**What happens:**
- The converter reads `myfile.md`
- It converts the Markdown to speech-friendly text
- It creates `myfile.txt` in the same folder
- You'll see a success message in the terminal

**Example output:**
```
Successfully converted: myfile.md -> myfile.txt
```

### Batch Mode

Process multiple Markdown files at once!

**Setup:**
1. Place all your `.md` files in the `input/` folder
2. Run the batch command

**Command:**
```
python converter.py --batch
```

**What happens:**
- The converter finds all `.md` files in the `input/` folder
- It converts each one to a `.txt` file
- The `.txt` files are saved in the `output/` folder
- Successfully processed `.md` files are moved to the `completed/` folder
- You'll see a summary of what was processed

**Example output:**
```
============================================================
Markdown to Speech-Friendly Text Converter - Batch Mode
============================================================
Input directory:     /path/to/markdown-speech-converter/input
Output directory:    /path/to/markdown-speech-converter/output
Completed directory: /path/to/markdown-speech-converter/completed
------------------------------------------------------------
Successfully converted: input/notes.md -> output/notes.txt
  Moved to: completed/notes.md
Successfully converted: input/article.md -> output/article.txt
  Moved to: completed/article.md
------------------------------------------------------------
SUMMARY
  Files processed successfully: 2
  Errors encountered: 0
```

### Dry Run Mode

Want to see what *would* happen without actually processing anything? Use dry run mode!

**Command:**
```
python converter.py --batch --dry-run
```

**What happens:**
- The converter shows you which files would be processed
- No files are actually converted or moved
- This is useful for checking that everything looks correct before committing

**Example output:**
```
============================================================
Markdown to Speech-Friendly Text Converter - Batch Mode
============================================================
Input directory:     /path/to/markdown-speech-converter/input
Output directory:    /path/to/markdown-speech-converter/output
Completed directory: /path/to/markdown-speech-converter/completed
------------------------------------------------------------
DRY RUN - No files will be processed.

Files that would be processed:
  input/notes.md -> output/notes.txt
  (would move input/notes.md to completed/notes.md)
  input/article.md -> output/article.txt
  (would move input/article.md to completed/article.md)

Total: 2 file(s) would be processed.
```

### Help Flag

Forgot how to use the converter? Just ask for help!

**Command:**
```
python converter.py --help
```

**Example output:**
```
usage: converter.py [-h] [--batch] [--dry-run] [file]

Convert Markdown files to speech-friendly plain text.

positional arguments:
  file        Markdown file to convert (single file mode)

optional arguments:
  -h, --help  show this help message and exit
  --batch     Process all .md files in the input/ directory
  --dry-run   Show what would be processed without actually processing (batch mode only)

Examples:
  converter.py myfile.md          Convert a single file (creates myfile.txt)
  converter.py --batch            Process all .md files in input/ directory
  converter.py --batch --dry-run  Preview what batch mode would process

Single file mode:
  Converts the specified .md file to a .txt file in the same directory.

Batch mode:
  Processes all .md files in the input/ directory.
  Output .txt files are written to the output/ directory.
  Successfully processed .md files are moved to the completed/ directory.
```

### Example: Input and Output Side by Side

Here's a complete example showing what the converter does:

**Input (example.md):**
```markdown
---
title: My Shopping List
---

# Weekly Groceries

Here's what I need to buy at **Amazon Fresh** this week.

## Produce

- Apples
- Bananas
- Spinach

## Dairy

1. Milk
2. Cheese
3. Yogurt

Don't forget to use this [coupon](https://www.amazon.com/coupons)!

> Remember: Buy organic when possible.

~~Buy candy~~ Stay healthy!

Here's some `inline code` and a code block:

```python
print("Hello, World!")
```

| Item | Price |
|------|-------|
| Milk | $4.99 |
```

**Output (example.txt):**
```
Title. My Shopping List.

Header one. Weekly Groceries.

Here's what I need to buy at Start boldface font. Amazon Fresh. End boldface font. this week.

Header two. Produce.

Start bulleted list.
Item. Apples.
Item. Bananas.
Item. Spinach.
End bulleted list.

Header two. Dairy.

Start numbered list.
One. Milk.
Two. Cheese.
Three. Yogurt.
End numbered list.

Don't forget to use this Link off amazon dot com.!

Start quotation. Remember: Buy organic when possible.. End quotation.

Start strikethrough. Buy candy. End strikethrough. Stay healthy!

Here's some Inline code omitted. and a code block:

Code block omitted.

Table omitted.
```

---

## Directory Structure

Here's what the project folder looks like:

```
markdown-speech-converter/
│
├── converter.py        # The main Python script that does the conversion
│
├── input/              # Place your .md files here for batch processing
│   └── (your .md files go here)
│
├── output/             # Converted .txt files appear here after batch processing
│   └── (converted .txt files appear here)
│
├── completed/          # Successfully processed .md files are moved here
│   └── (processed .md files are moved here)
│
├── requirements.txt    # List of Python dependencies (mostly empty for this project)
│
├── .gitignore          # Tells Git which files to ignore (Python-specific)
│
├── LICENSE             # MIT License - explains how others can use this code
│
└── README.md           # This file! Documentation for the project
```

**What each file/folder is for:**

| File/Folder | Purpose |
|-------------|---------|
| `converter.py` | The heart of the project—this is the Python script that reads Markdown and outputs speech-friendly text |
| `input/` | When using batch mode, put all your `.md` files in this folder. The converter will process everything here. |
| `output/` | Batch mode saves all converted `.txt` files here. Your original files stay intact! |
| `completed/` | After successful conversion, the original `.md` files are moved here so you know what's been processed |
| `requirements.txt` | Standard Python file listing dependencies. This project uses only built-in libraries, but the file is included as best practice |
| `.gitignore` | Tells Git (version control software) which files to ignore, like temporary files and cache |
| `LICENSE` | Legal stuff—this project uses the MIT License, which means you can use it freely |
| `README.md` | You're reading it! This documentation file |

---

## How It Works (Technical Explanation)

### Conversion Process Overview

When you run the converter, here's what happens step by step:

1. **File Reading**: The script reads the entire Markdown file into memory as text.

2. **YAML Frontmatter Detection**: If the file starts with `---`, the script looks for a title in the YAML metadata and converts it first.

3. **Line-by-Line Processing**: The script goes through the file line by line, looking for:
   - Code blocks (fenced with ``` or indented)
   - Tables
   - Headers
   - Lists (bulleted, numbered, and task lists)
   - Blockquotes
   - Horizontal rules
   - Regular paragraphs

4. **Inline Processing**: Within each line, the script converts:
   - Images
   - Links
   - Bold text
   - Italic text
   - Strikethrough
   - Inline code
   - Footnotes

5. **Cleanup**: Multiple blank lines are collapsed to single blank lines, and any remaining Markdown syntax is stripped.

6. **Output**: The final text is written to a `.txt` file.

### Complete Conversion Rules Table

Here's exactly how each Markdown element is converted:

| Markdown Element | Example Input | Speech-Friendly Output |
|-----------------|---------------|----------------------|
| **Title (YAML)** | `title: My Doc` | `Title. My Doc.` |
| **Title (first H1)** | `# My Doc` | `Title. My Doc.` |
| **Header 1** | `# Heading` | `Header one. Heading.` |
| **Header 2** | `## Heading` | `Header two. Heading.` |
| **Header 3** | `### Heading` | `Header three. Heading.` |
| **Header 4** | `#### Heading` | `Header four. Heading.` |
| **Header 5** | `##### Heading` | `Header five. Heading.` |
| **Header 6** | `###### Heading` | `Header six. Heading.` |
| **Bold** | `**text**` or `__text__` | `Start boldface font. text. End boldface font.` |
| **Italic** | `*text*` or `_text_` | `Start italic font. text. End italic font.` |
| **Strikethrough** | `~~text~~` | `Start strikethrough. text. End strikethrough.` |
| **Bulleted List** | `- item` | `Start bulleted list.` `Item. item.` `End bulleted list.` |
| **Numbered List** | `1. item` | `Start numbered list.` `One. item.` `End numbered list.` |
| **Task List (unchecked)** | `- [ ] task` | `Start task list.` `Unchecked. task.` `End task list.` |
| **Task List (checked)** | `- [x] task` | `Start task list.` `Checked. task.` `End task list.` |
| **Link** | `[text](https://amazon.com/page)` | `Link off amazon dot com.` |
| **Image (with alt)** | `![alt text](url)` | `Image. alt text.` |
| **Image (no alt)** | `![](url)` | *(skipped entirely)* |
| **Blockquote** | `> quote` | `Start quotation. quote. End quotation.` |
| **Inline Code** | `` `code` `` | `Inline code omitted.` |
| **Code Block** | ` ``` code ``` ` | `Code block omitted.` |
| **Table** | `\| a \| b \|` | `Table omitted.` |
| **Horizontal Rule** | `---` or `***` or `___` | `Section break.` |
| **Footnote** | `[^1]` | `Footnote. text.` |

---

## Customization

Want to change how the converter speaks certain elements? You can easily modify the script!

### Where to Make Changes

Open `converter.py` in any text editor. The conversion phrases are defined throughout the script. Here are some key locations:

**Header levels** (around line 150-160):
```python
level_words = ["one", "two", "three", "four", "five", "six"]
result_lines.append(f"Header {level_words[level-1]}. {process_inline_markdown(header_text)}.")
```
Change `"Header"` to `"Section"` or whatever you prefer.

**Bold text** (around line 300):
```python
text = re.sub(r'\*\*([^*]+)\*\*', r'Start boldface font. \1. End boldface font.', text)
```
Change `"Start boldface font"` and `"End boldface font"` to your preferred phrases.

**List markers** (around line 180-200):
```python
result_lines.append("Start bulleted list.")
result_lines.append(f"Item. {process_inline_markdown(item_text)}.")
result_lines.append("End bulleted list.")
```
Customize these phrases as desired.

**Number words** (at the top of the file):
The `NUMBER_WORDS` list contains English words for numbers 1-100. You can modify these if needed.

### Tips for Customization

1. **Make a backup** before editing: `cp converter.py converter.py.backup`
2. **Test after changes**: Try converting a sample file to make sure your changes work
3. **Keep the regex patterns**: Only change the text inside quotes, not the code structure
4. **Preserve the periods**: They help TTS software pause appropriately

---

## Troubleshooting / FAQ

### "python not found" or "python is not recognized"

**Try using `python3` instead:**
```
python3 converter.py myfile.md
```

**If that doesn't work**, Python might not be installed or not added to your PATH. See the [Installing Python](#installing-python) section.

### "No module named..." error

This shouldn't happen since the project uses only built-in libraries, but if it does:
```
pip install -r requirements.txt
```
Or:
```
pip3 install -r requirements.txt
```

### The converted file has weird characters

Make sure your Markdown file is saved with UTF-8 encoding. Most modern text editors use this by default, but if you're having issues:
- In VS Code: Look at the bottom-right corner, click on the encoding, select "Save with Encoding" → "UTF-8"
- In Notepad++: Encoding menu → Convert to UTF-8

### A specific Markdown element isn't being converted correctly

The converter handles standard Markdown syntax. If you're using extended or non-standard syntax, it might not convert perfectly. You can:
1. Check if the element is in the [conversion rules table](#complete-conversion-rules-table)
2. [Open an issue](https://github.com/YOUR_USERNAME/markdown-speech-converter/issues) describing the problem
3. Try [customizing](#customization) the converter to handle your use case

### Batch mode isn't finding my files

Make sure:
1. Your files are in the `input/` folder (not a subfolder)
2. Your files have the `.md` extension (not `.markdown` or `.txt`)
3. You're running the command from the project directory

### The script crashed or gave an error

Malformed Markdown shouldn't crash the script, but if it does:
1. Try the file in single-file mode to get a more specific error
2. Check that the file is a valid text file (not corrupted)
3. [Open an issue](https://github.com/YOUR_USERNAME/markdown-speech-converter/issues) with the error message and a sample of the problematic Markdown

### How do I process files from a different folder?

Currently, batch mode only processes files in the `input/` folder. For single-file mode, you can specify any path:
```
python converter.py /path/to/your/file.md
```

The output will be created in the same folder as the input file.

---

## Contributing

**What does "contributing" mean?**

Contributing means helping improve this project! You can contribute by:
- Reporting bugs (problems you find)
- Suggesting new features
- Improving the documentation
- Writing code to fix issues or add features

**How to contribute (for beginners):**

1. **Fork the repository**
   - Go to the project page on GitHub
   - Click the "Fork" button in the top-right corner
   - This creates your own copy of the project

2. **Clone your fork**
   ```
   git clone https://github.com/YOUR_USERNAME/markdown-speech-converter.git
   ```

3. **Make your changes**
   - Edit files as needed
   - Test to make sure everything works

4. **Commit your changes**
   ```
   git add .
   git commit -m "Description of what you changed"
   ```

5. **Push to your fork**
   ```
   git push origin main
   ```

6. **Submit a pull request**
   - Go to your fork on GitHub
   - Click "Pull request"
   - Describe your changes and submit

Don't worry if this seems complicated—feel free to just [open an issue](https://github.com/YOUR_USERNAME/markdown-speech-converter/issues) describing what you'd like to change, and we can help from there!

---

## License

This project is licensed under the **MIT License**.

**What does that mean in plain English?**

The MIT License is one of the most permissive open-source licenses. It means:

- **You CAN** use this software for any purpose (personal, commercial, whatever)
- **You CAN** modify the code however you want
- **You CAN** distribute copies of this software
- **You CAN** include this in your own projects
- **You MUST** include the original copyright notice if you distribute the software
- **The software comes "AS IS"** without any warranty

Basically: Use it freely, just don't blame us if something goes wrong!

See the [LICENSE](LICENSE) file for the full legal text.

---

## Acknowledgments / Contact

**Project Author:**
[Your Name Here]

**Contact:**
[Your email or social media]

**Acknowledgments:**
- This project was created with assistance from Claude (Anthropic)
- Inspired by the need for accessible documentation

**Found this useful?**
- Give it a star on GitHub!
- Share it with others who might benefit
- [Open an issue](https://github.com/YOUR_USERNAME/markdown-speech-converter/issues) with feedback

---

## Changelog

All notable changes to this project will be documented here.

### [1.0.0] - 2025-12-05

**Initial Release**

- Single file mode for converting individual Markdown files
- Batch mode for processing multiple files at once
- Automatic file organization (input → output, processed → completed)
- Dry-run mode for previewing batch operations
- Comprehensive Markdown element support:
  - Headers (H1-H6)
  - Bold, italic, and strikethrough text
  - Bulleted, numbered, and task lists
  - Links with smart domain extraction
  - Images (with alt text)
  - Blockquotes
  - Code blocks and inline code
  - Tables
  - Horizontal rules
  - Footnotes
  - YAML frontmatter (title extraction)
- Cross-platform support (Windows, macOS, Linux)
- No external dependencies required

---

*Thank you for using the Markdown to Speech-Friendly Text Converter! We hope it makes your documents more accessible and easier to consume.*
