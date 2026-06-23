import os
import shutil

# Folder to organize
source_folder = os.path.join(
    os.path.dirname(__file__),
    "test_files"
)

# Create test_files folder if it doesn't exist
os.makedirs(source_folder, exist_ok=True)

file_types = {
    "Images": [".jpg", ".jpeg", ".png", ".gif"],
    "Documents": [".pdf", ".docx", ".txt"],
    "Videos": [".mp4", ".avi", ".mov"],
    "Archives": [".zip", ".rar", ".7z"]
}

print(f"Looking in: {source_folder}")

files_found = False

for filename in os.listdir(source_folder):

    file_path = os.path.join(source_folder, filename)

    # Skip folders
    if not os.path.isfile(file_path):
        continue

    files_found = True

    extension = os.path.splitext(filename)[1].lower()

    moved = False

    for category, extensions in file_types.items():

        if extension in extensions:

            destination_folder = os.path.join(
                source_folder,
                category
            )

            os.makedirs(destination_folder, exist_ok=True)

            shutil.move(
                file_path,
                os.path.join(destination_folder, filename)
            )

            print(f"Moved: {filename} -> {category}")
            moved = True
            break

    if not moved:
        other_folder = os.path.join(source_folder, "Other")
        os.makedirs(other_folder, exist_ok=True)

        shutil.move(
            file_path,
            os.path.join(other_folder, filename)
        )

        print(f"Moved: {filename} -> Other")

if not files_found:
    print("No files found inside test_files folder.")

print("Organization complete!")