import sys
import shutil
from pathlib import Path

folder_path=input("Enter folder path: ").strip()
folder = Path(folder_path)

if not folder.is_dir():
    print("Invalid folder path")
    exit()

print("Selected folder:", folder.resolve())
confirm = input("Do you want to organize this folder? (yes/no): ").strip().lower()

if confirm.lower() != "yes":
    print("Operation cancelled")
    sys.exit()

processed_count = 0
for file in folder.iterdir():
    if not file.is_file():
        continue
    extension = file.suffix.lower()
    if extension in [".jpg", ".jpeg", ".png", ".gif"]:
        category = "Images"
    elif extension in [".pdf", ".docx", ".txt"]:
        category = "Documents"
    elif extension in [".mp3", ".wav"]:
        category = "Audio"
    elif extension in [".py"]:
        category = "Python"
    else:
        category = "Others"
    destination = folder / category
    destination.mkdir(parents=True, exist_ok=True)
    new_file = destination / file.name
    counter = 1
    while new_file.exists():
        new_file = destination / f"{file.stem}_{counter}{file.suffix}"
        counter += 1

    try:
        shutil.move(str(file), str(new_file))
        processed_count+=1
        print(file.name, "->", category)

    except OSError as error:
        print("Could not move", file.name, ":", error)

print("Files processed:", processed_count)
print("File organization completed!")
   
