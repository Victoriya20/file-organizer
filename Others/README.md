# File Organizer

A simple Python script that organizes files in a folder into subfolders by file type (Images, Documents, Archives, Audio, Video, Code, Installers, Others).

## Features
- Organizes files by extension into named folders.
- Handles duplicate filenames (appends `(1)`, `(2)`, ...).
- Optional `--dry-run` to preview changes.
- Optional `--recursive` to organize subfolders.

## Files in this repo
- `organizer.py` — main script.
- `README.md` — this file.
- `.gitignore` — common ignores.

## Quick start

1. Copy the project to your machine or clone the repo.
2. Open a terminal and go to the project folder.
3. Run (organize current folder):
   ```
   python organizer.py
   ```
   Or organize a specific folder:
   ```
   python organizer.py /path/to/folder
   ```
   Dry run:
   ```
   python organizer.py /path/to/folder --dry-run
   ```
   Recursive:
   ```
   python organizer.py /path/to/folder --recursive
   ```

## Example using a file from your machine
Suppose you want to organize the folder containing this example file:
`/mnt/data/Screenshot (7).png`

Running:
```
python organizer.py /mnt/data
```
will move `/mnt/data/Screenshot (7).png` into `/mnt/data/Images/Screenshot (7).png`.

## How to upload to GitHub
1. Create a new repository on GitHub (e.g., `file-organizer`).
2. In your local project folder:
   ```
   git init
   git add .
   git commit -m "Initial commit - file organizer"
   git branch -M main
   git remote add origin https://github.com/your-username/file-organizer.git
   git push -u origin main
   ```
3. Done — your project is on GitHub!

## License
MIT
