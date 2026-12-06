from pathlib import Path
import sys

def most_common_extension(folder):
    extension={}

    for file in folder.rglob("*"):
        if file.is_file():
            ext=file.suffix.lower()

            if ext:
                if ext in extension:
                    extension[ext]+=1
                else:
                    extension[ext]=1
    if not extension:
        print("No files found")
        return

    max_count=max(extension.values())

    for ext, count in extension.items():
        if count == max_count:
            print(f"Most common extension: {ext}")
            print(f"Count: {count}")

if __name__ == "__main__":
    folder=Path(sys.argv[1])
    most_common_extension(folder)
