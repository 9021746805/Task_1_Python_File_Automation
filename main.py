
import os
import csv
import shutil

# Project folder paths
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
INPUT_DIR = os.path.join(BASE_DIR, "input")
OUTPUT_DIR = os.path.join(BASE_DIR, "output")
BACKUP_DIR = os.path.join(BASE_DIR, "backup")

# Create required folders automatically
for folder in [INPUT_DIR, OUTPUT_DIR, BACKUP_DIR]:
    os.makedirs(folder, exist_ok=True)


# 1. Create and write a text file
def write_text_file():
    try:
        file_path = os.path.join(INPUT_DIR, "sample.txt")

        with open(file_path, "w", encoding="utf-8") as file:
            file.write("Welcome to Python File Automation!\n")
            file.write("This project demonstrates file handling.\n")
            file.write("Python makes file operations easier.\n")

        print("Text file created successfully.")

    except OSError as error:
        print("Error writing text file:", error)


# 2. Read a text file
def read_text_file():
    try:
        file_path = os.path.join(INPUT_DIR, "sample.txt")

        with open(file_path, "r", encoding="utf-8") as file:
            content = file.read()

        print("\nText File Content:")
        print(content)

    except FileNotFoundError:
        print("Error: Text file not found.")

    except OSError as error:
        print("Error reading file:", error)


# 3. Create and write a CSV file
def write_csv_file():
    try:
        file_path = os.path.join(INPUT_DIR, "students.csv")

        students = [
            ["ID", "Name", "Marks"],
            [1, "Swapnil", 85],
            [2, "Rahul", 90],
            [3, "Amit", 78]
        ]

        with open(file_path, "w", newline="", encoding="utf-8") as file:
            writer = csv.writer(file)
            writer.writerows(students)

        print("CSV file created successfully.")

    except OSError as error:
        print("Error creating CSV:", error)


# 4. Read CSV file
def read_csv_file():
    try:
        file_path = os.path.join(INPUT_DIR, "students.csv")

        with open(file_path, "r", newline="", encoding="utf-8") as file:
            reader = csv.reader(file)

            print("\nStudent Records:")
            for row in reader:
                print(row)

    except FileNotFoundError:
        print("Error: CSV file not found.")

    except OSError as error:
        print("Error reading CSV:", error)


# 5. Rename a file
def rename_file():
    try:
        old_path = os.path.join(INPUT_DIR, "sample.txt")
        new_path = os.path.join(INPUT_DIR, "renamed_sample.txt")

        if not os.path.exists(old_path):
            print("File not found.")
            return

        if os.path.exists(new_path):
            print("Renamed file already exists.")
            return

        os.rename(old_path, new_path)
        print("File renamed successfully.")

    except OSError as error:
        print("Error renaming file:", error)


# 6. Move a file
def move_file():
    try:
        source = os.path.join(INPUT_DIR, "students.csv")
        destination = os.path.join(BACKUP_DIR, "students.csv")

        if not os.path.exists(source):
            print("Source file not found.")
            return

        if os.path.exists(destination):
            print("Destination file already exists.")
            return

        shutil.move(source, destination)
        print("File moved to backup folder successfully.")

    except OSError as error:
        print("Error moving file:", error)


# 7. Delete a file
def delete_file():
    try:
        file_path = os.path.join(OUTPUT_DIR, "processed.txt")

        if not os.path.exists(file_path):
            print("File not found. Nothing to delete.")
            return

        os.remove(file_path)
        print("File deleted successfully.")

    except OSError as error:
        print("Error deleting file:", error)


# Main menu
def main():
    while True:
        print("\n PYTHON FILE AUTOMATION ")
        print("1. Write Text File")
        print("2. Read Text File")
        print("3. Write CSV File")
        print("4. Read CSV File")
        print("5. Rename File")
        print("6. Move File")
        print("7. Delete Processed File")
        print("8. Exit")

        choice = input("\nEnter your choice (1-8): ")

        if choice == "1":
            write_text_file()

        elif choice == "2":
            read_text_file()

        elif choice == "3":
            write_csv_file()

        elif choice == "4":
            read_csv_file()

        elif choice == "5":
            rename_file()

        elif choice == "6":
            move_file()

        elif choice == "7":
            delete_file()

        elif choice == "8":
            print("Thank you for using Python File Automation!")
            break

        else:
            print("Invalid choice. Please enter a number from 1 to 8.")


# Program execution starts here
if __name__ == "__main__":
    main()
