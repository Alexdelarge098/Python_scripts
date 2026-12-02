from pathlib import Path
import sys
from datetime import datetime

def find_oldest_file(directory):
    oldest_file=None
    oldest_time=float("inf")

    for file in directory.rglob("*"):
        if file.is_file():
            modified_time=file.stat().st_mtime

            if modified_time < oldest_time:
                oldest_time=modified_time
                oldest_file=file 

    if oldest_file:
        print(f" oldest file: {oldest_file.name}")
        print(f" Location: {oldest_file.parent}")

        readable_time=datetime.fromtimestamp(oldest_time)
        print(
            f"Modified on : "
            f"{readable_time.strftime('%Y-%m-%d %H:%M:%S')}"
        )
    else:
        print("No files found in the directory.")

if __name__ == "__main__":
    directory=Path(sys.argv[1])
    find_oldest_file(directory)
