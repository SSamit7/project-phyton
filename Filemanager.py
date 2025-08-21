import os
import shutil

# Define the folder you want to organize
SOURCE_FOLDER = r"E:\Cheaking_Program"  # Change this to your target folder

# Define file type categories
CATEGORIES = {
    "Images": [".jpg", ".jpeg", ".png", ".gif", ".bmp", ".tiff", ".webp"],
    "Documents": [".pdf", ".doc", ".docx", ".txt", ".xls", ".xlsx", ".ppt", ".pptx"],
    "Videos": [".mp4", ".mov", ".avi", ".mkv", ".flv", ".wmv"],
    "Music": [".mp3", ".wav", ".aac", ".flac", ".ogg"],
    "Archives": [".zip", ".rar", ".7z", ".tar", ".gz"],
    "Programs": [".exe", ".msi", ".apk"],
    "Others": []  # This will catch anything that doesn't match above
}

# Function to get the category based on file extension
def get_category(file_extension):
    for category, extensions in CATEGORIES.items():
        if file_extension.lower() in extensions:
            return category
    return "Others"

# Loop through all files in the folder and organize them
for item in os.listdir(SOURCE_FOLDER):
    item_path = os.path.join(SOURCE_FOLDER, item)

    if os.path.isfile(item_path):  # Only process files, not directories
        _, ext = os.path.splitext(item)  # Split filename and extension
        category = get_category(ext)  # Get the file's category

        category_folder = os.path.join(SOURCE_FOLDER, category)  # Create path for category folder
        os.makedirs(category_folder, exist_ok=True)  # Create folder if it doesn't exist

        shutil.move(item_path, os.path.join(category_folder, item))  # Move file to category folder

# Print a success message once all files are organized
print("✅ Folder organized successfully!")
