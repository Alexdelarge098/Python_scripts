from pathlib import Path 
import sys

def find_longest_filename(folder):
    longest_name=""

    for file in folder.rglob("*"):
        if file.is_file():
            if len(file.name) > len(longest_name):
                longest_name=file.name

    if longest_name:
        print(f"Longest name:{longest_name}")
        print(f"Length:{len(longest_name)} Characters")
    else:
        print("No files found")

if __name__=="__main__":
    folder=Path(sys.argv[1])
    find_longest_filename(folder)
