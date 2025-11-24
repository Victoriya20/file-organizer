# sample_run.py
# This file shows how to call the organizer programmatically.

from organizer import organize
from pathlib import Path

folder = Path('/mnt/data')  # <-- sample folder with your uploaded screenshot
moved = organize(folder, dry_run=True, recursive=False)
print('Dry run results:')
for s,d in moved:
    print(s,'->',d)
