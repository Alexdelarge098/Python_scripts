from pathlib import Path
import sys

folder=Path(sys.argv[1])

pdf_count=0
py_count=0
tx_count=0

for file in folder.rglob("*"):
    if file.is_file():
        if file.suffix == ".pdf":
            pdf_count += 1
        elif file.suffix == ".py":
            py_count += 1
        elif file.suffix == ".txt":
            tx_count += 1

print("File report")
print("-" * 20)

print(f"PDF files: {pdf_count}")
print(f"Python files: {py_count}")
print(f"Text files: {tx_count}")
