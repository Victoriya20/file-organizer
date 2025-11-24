"""Simple File Organizer

Usage:
    python organizer.py [target_folder] [--dry-run] [--recursive]

Examples:
    python organizer.py               # organize current directory
    python organizer.py /path/to/dir  # organize specific folder
    python organizer.py /path/to/dir --dry-run
"""

import sys
from pathlib import Path
import shutil
import argparse

EXT_FOLDERS = {
    'Images': ['.jpg', '.jpeg', '.png', '.gif', '.bmp', '.svg', '.webp'],
    'Documents': ['.pdf', '.docx', '.doc', '.txt', '.odt', '.pptx', '.xlsx', '.csv'],
    'Archives': ['.zip', '.tar', '.gz', '.rar', '.7z'],
    'Audio': ['.mp3', '.wav', '.ogg', '.flac', '.m4a'],
    'Video': ['.mp4', '.mkv', '.mov', '.avi', '.webm'],
    'Code': ['.py', '.js', '.html', '.css', '.php', '.java', '.c', '.cpp', '.json', '.xml'],
    'Installers': ['.exe', '.msi', '.deb', '.rpm'],
    'Others': []
}

def get_folder_for_ext(ext):
    for folder, exts in EXT_FOLDERS.items():
        if ext.lower() in exts:
            return folder
    return 'Others'

def organize(folder: Path, dry_run=False, recursive=False):
    moved = []
    for p in folder.iterdir():
        if p.is_dir():
            # skip folders created by this script
            if p.name in EXT_FOLDERS.keys():
                continue
            if recursive:
                moved += organize(p, dry_run=dry_run, recursive=recursive)
            continue
        ext = p.suffix.lower()
        dest_folder = get_folder_for_ext(ext)
        dest = folder / dest_folder
        dest.mkdir(exist_ok=True)
        dest_path = dest / p.name
        # handle duplicates
        counter = 1
        while dest_path.exists():
            dest_path = dest / f"{p.stem}({counter}){p.suffix}"
            counter += 1
        if dry_run:
            moved.append((str(p), str(dest_path)))
        else:
            shutil.move(str(p), str(dest_path))
            moved.append((str(p), str(dest_path)))
    return moved

def main():
    parser = argparse.ArgumentParser(description='Organize files in a folder by file type.')
    parser.add_argument('target', nargs='?', default='.', help='Target folder to organize (default: current dir)')
    parser.add_argument('--dry-run', action='store_true', help='Show what would be moved without moving')
    parser.add_argument('--recursive', action='store_true', help='Organize files in subfolders as well')
    args = parser.parse_args()

    folder = Path(args.target).expanduser().resolve()
    if not folder.exists() or not folder.is_dir():
        print('Target folder does not exist or is not a directory:', folder)
        sys.exit(1)

    moved = organize(folder, dry_run=args.dry_run, recursive=args.recursive)
    if args.dry_run:
        print('Dry run - files that would be moved:')
    else:
        print('Moved files:')
    for src, dst in moved:
        print(f"{src}  ->  {dst}")

if __name__ == '__main__':
    main()
