from pathlib import Path 
import sys 

def find_smallest_file(folder):
    smallest_file=None 
    smallest_size=float("inf")

    for file in folder.rglob("*"):
        if file.is_file():
            size=file.stat().st_size

            if size < smallest_size:
                smallest_size = size 
                smallest_file = file 

    if smallest_file:
        print(f"Smallest files; {smallest_file.name}")
        print(f"location:{smallest_file.parent}")
        print(f"size: {smallest_size} bytes")
    else:
        print("No files found")

if __name__=="__main__":
    folder=Path(sys.argv[1])
    find_smallest_file(folder)
