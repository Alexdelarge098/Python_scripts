from pathlib import Path
import sys 

def count_hidden_files(folder):
    count = 0

    for file in folder.rglob("*"):
        if file.is_file() and file.name.startswith('.'):
            count += 1

    if count == 0:
        print("No hidden files found.")

    print(f"\nTotal hidden files found: {count}")

if __name__ == "__main__":
    folder=Path(sys.argv[1])
    count_hidden_files(folder)
