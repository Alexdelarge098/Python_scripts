from pathlib import Path
import sys 

folder=Path(sys.argv[1])

count=0

for file in folder.rglob("*.pdf"):
    if file.is_file():
        print(file.name)
        count +=1
        
if count == 0:
    print("The PDF files are not found")
        

print(f"\n Total PDF files:{count}")

