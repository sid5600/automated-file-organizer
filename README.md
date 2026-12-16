# Automated File Organizer

A Python script that automatically organizes files into folders based on their file extensions.

## Features

- Organizes files into categories.
- Supports images, documents, audio, and Python files.
- Moves unknown file types into an Others folder.
- Handles duplicate filenames automatically.
- Validates folder paths.
- Asks for confirmation before organizing.
- Reports the number of files processed.

## Categories

| Category | Extensions |
|---|---|
| Images | jpg, jpeg, png, gif |
| Documents | pdf, docx, txt |
| Audio | mp3, wav |
| Python | py |
| Others | All remaining files |

## Requirements

- Python 3
- No external libraries required.

## How to Run

```bash
python3 main.py
