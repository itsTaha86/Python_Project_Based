# This program needs many things to do (Actully it doesn't work correctly -_-)



# imports and global variables
import shutil
from pathlib import Path

BASE_DIR = Path(r"B:\Downloads")
FINAL_DIR = Path("B:\Sorted")

# filter by extensions
FILE_CATEGORIES = {

    "images": [".jpg", ".jpeg", ".png", ".gif", ".bmp", ".tiff", ".svg", ".webp"],

    "documents": [".pdf", ".doc", ".docx", ".txt", ".xls", ".xlsx", ".ppt", ".pptx"],

    "videos": [".mp4", ".mkv", ".avi", ".mov", ".wmv"],

    "audio": [".mp3", ".wav", ".aac", ".flac", ".ogg"],

    "archives": [".zip", ".rar", ".tar", ".gz", ".7z"],

    "subtitles": [".srt"]

}

# make the sorted dir
def make_sorted_dir():
    for category,_ in FILE_CATEGORIES.items():
        (FINAL_DIR / category).mkdir(parents=True, exist_ok=True)



# move files to the sorted dir
def move_to_sorted():
    for file in BASE_DIR.rglob("*"):
        for categories, extensions in FILE_CATEGORIES.items():
            if file.suffix in extensions:
                try:
                    shutil.move(file, FINAL_DIR / categories)
                except shutil.SameFileError:
                    pass
                except shutil.Error: #This part should get fixed
                    pass
                




# run the program |__ if you want (-|-)__|
make_sorted_dir()
move_to_sorted()
