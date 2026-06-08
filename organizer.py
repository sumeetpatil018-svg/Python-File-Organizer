import os
import shutil
import logging

# Configure logging
logging.basicConfig(
    filename='operations.log',
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)

def organize_files(folder_path):

    try:
        # Check folder exists
        if not os.path.exists(folder_path):
            print("Folder does not exist.")
            return

        # List all files
        files = os.listdir(folder_path)

        for file in files:

            file_path = os.path.join(folder_path, file)

            # Skip folders
            if os.path.isdir(file_path):
                continue

            # Get extension
            extension = file.split('.')[-1].lower()

            # Create folder name
            target_folder = os.path.join(
                folder_path,
                extension.upper() + "_Files"
            )

            # Create folder if not exists
            if not os.path.exists(target_folder):
                os.makedirs(target_folder)

            # Rename file
            new_name = "File_" + file
            new_file_path = os.path.join(folder_path, new_name)

            os.rename(file_path, new_file_path)

            # Move file
            shutil.move(new_file_path, target_folder)

            # Log operation
            logging.info(f"{file} organized successfully")

            print(f"{file} organized successfully")


    except PermissionError:
        print("Permission denied.")

    except FileNotFoundError:
        print("File not found.")

    except Exception as e:
        print("Error:", e)
        logging.error(str(e))


# Main Program
print("===== FILE ORGANIZER =====")

folder = input("Enter folder path: ")

organize_files(folder)
