from pathlib import Path
import sys

def find_large_logs(folder):
    count=0
    size_limit_mb=10

    for file in folder.rglob("*.log"):
        if file.is_file():
            size_mb=file.stat().st_size / (1024 * 1024)
            if size_mb > size_limit_mb:
                print(
                    f"{file.name}:"
                    f" {size_mb:.2f} MB"
                )
                count+=1

    if count == 0:
        print("No large log files found.")

    print(f"Total large log files found: {count}")
