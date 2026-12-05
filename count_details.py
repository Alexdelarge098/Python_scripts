from pathlib import Path
import sys

def analyze_file(file_path):
    with open(file_path,"r",encoding="utf-8") as file:
        content=file.read()

        lines=len(content.splitlines())
        words=len(content.split())
        characters=len(content)

        print("Files analysis Report")
        print("-"*30)
        print(f"Lines: {lines}")
        print(f"Words: {words}")
        print(f"Characters: {characters}")

if __name__ == "__main__":
    file_path=Path(sys.argv[1])
    analyze_file(file_path)
