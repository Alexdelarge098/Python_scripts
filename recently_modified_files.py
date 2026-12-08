from pathlib import Path
import sys

def recent_files(folder):
    files=[]

    for file in folder.rglob('*'):
        if file.is_file():
            files.append(
                (file.stat().st_mtime, file)
            )
    files.sort(reverse=True)

    print("Top 5 recently modified files:")
    print("-"* 50)

    for modified_time, file in files[:5]:
        print(file.name)

if __name__ == "__main__":
    folder=Path(sys.argv[1])
    recent_files(folder)
