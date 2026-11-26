# Python File Handling & Automation

## Project Overview

The **Python File Handling & Automation** project is developed to demonstrate the practical implementation of Python file handling, automation, and exception management.

This project allows users to perform various file operations, including creating, reading, writing, renaming, moving, and deleting files. It provides a menu-driven interface that makes file management simple and efficient.

## Objective

The main objective of this project is to understand Python fundamentals and develop practical skills in:

- Reading and writing text files.
- Creating and processing CSV files.
- Automating file operations.
- Renaming, moving, and deleting files.
- Handling exceptions using `try-except`.
- Managing directories using Python modules.

## Technologies Used

| Technology   | Purpose                       |
| ------------ | ----------------------------- |
| Python 3.x   | Programming language          |
| CSV          | CSV file processing           |
| OS           | File and directory management |
| Shutil       | Moving files                  |
| VS Code      | Code editor                   |
| Git & GitHub | Version control               |

## Project Structure

Python_File_Automation/
│
├── main.py
├── input/
│ ├── sample.txt
│ └── students.csv
│
├── output/
│ └── processed.txt
│
├── backup/
│
├── screenshots/
│
└── README.md

## Features

1. **Text File Handling:** Creates, writes, and reads text files.
2. **CSV File Handling:** Creates and reads student records stored in CSV format.
3. **File Renaming:** Renames existing files automatically.
4. **File Moving:** Moves files from one directory to another using the Shutil module.
5. **File Deletion:** Deletes specified files from the output directory.
6. **Exception Handling:** Handles errors such as missing files and file operation failures.
7. **Menu-Driven Interface:** Allows users to select file operations through a simple terminal menu.

## Installation and Setup

### Prerequisites

- Python 3.x installed on your computer.
- Visual Studio Code or any Python-supported IDE.

### Step 1: Clone the Repository

```bash
git clone https://github.com/your-username/Python-File-Handling-Automation.git
```

### Step 2: Open the Project

```bash
cd Python-File-Handling-Automation
```

### Step 3: Run the Program

```bash
python main.py
```

## How to Use

After executing the program, a menu will appear:

```text
========== PYTHON FILE AUTOMATION ==========

1. Write Text File
2. Read Text File
3. Write CSV File
4. Read CSV File
5. Rename File
6. Move File
7. Delete Processed File
8. Exit

Enter your choice (1-8):
```

Enter the corresponding number to perform the required operation.

## Sample Output

```text
Text file created successfully.

Text File Content:
Welcome to Python File Automation!
This project demonstrates file handling.
Python makes file operations easier.

CSV file created successfully.

Student Records:
['ID', 'Name', 'Marks']
['1', 'Swapnil', '85']
['2', 'Rahul', '90']
['3', 'Amit', '78']

File renamed successfully.
File moved to backup folder successfully.
```

## Python Concepts Implemented

- File handling using `open()`.
- File reading using `read()`.
- File writing using `write()`.
- CSV processing using `csv.reader()` and `csv.writer()`.
- File management using `os` module.
- File movement using `shutil.move()`.
- Exception handling using `try-except`.
- Directory creation using `os.makedirs()`.

## Learning Outcomes

Through this project, I learned:

- How to perform file operations using Python.
- How to automate repetitive file management tasks.
- How to work with text and CSV files.
- How to use built-in Python modules.
- How to handle runtime errors and exceptions.
- How to organize Python projects using directories.

## Future Improvements

- Add a graphical user interface using Tkinter.
- Support multiple file formats.
- Add automatic backup functionality.
- Implement file searching and filtering.
- Generate automated file operation reports.

## Internship Task

**Task Name:** Python File Handling & Automation

**Task Number:** Task 1

**Domain:** Python Development

**Status:** Completed

---

**Developed as part of a Python Development Internship.**

**Author:** Swapnil Narwade

**GitHub:** https://github.com/9021746805/Task_1_Python_File_Automation.git
