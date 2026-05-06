import os
import shutil

# Folder to organize
source_folder = "test_folder"

# File type mapping
file_types = {
    "Images": [".jpg", ".png", ".jpeg"],
    "Docs": [".pdf", ".txt", ".docx"],
    "Code": [".py", ".cpp", ".c"]
}

def organize_files():
    for file in os.listdir(source_folder):
        file_path = os.path.join(source_folder, file)

        if os.path.isfile(file_path):
            moved = False

            for folder, extensions in file_types.items():
                if any(file.endswith(ext) for ext in extensions):
                    dest_folder = os.path.join(source_folder, folder)

                    os.makedirs(dest_folder, exist_ok=True)
                    shutil.move(file_path, os.path.join(dest_folder, file))

                    moved = True
                    break

            if not moved:
                other_folder = os.path.join(source_folder, "Others")
                os.makedirs(other_folder, exist_ok=True)
                shutil.move(file_path, os.path.join(other_folder, file))

organize_files()
print("Files organized successfully!")