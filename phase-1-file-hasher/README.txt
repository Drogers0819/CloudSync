FILE HASHER
===========

DESCRIPTION:
This tool generates a unique SHA-256 fingerprint for any file. 
Use it to verify file integrity, detect unwanted modifications, 
or confirm that two files are identical.

FEATURES:
- Works with any file type
- Displays file name, size, extension, and SHA-256 hash
- Detects missing or invalid paths
- Simple command-line interface

REQUIREMENTS:
- Python 3.x (no external libraries required)

USAGE:
1. Run the program:
      python file_hasher_final.py
2. Enter the path to any file when prompted.
3. Review the displayed file information and SHA-256 hash.
4. Type 'quit' to exit the program.

EXAMPLES:
- Hash a document: document.txt
- Hash an image: photo.jpg
- Hash a Python script: mycode.py
- Hash using an absolute path: C:/Users/You/Desktop/file.pdf

WHY IT'S USEFUL:
- Verify downloaded files are not corrupted
- Confirm that backups match originals
- Detect tampering or unexpected changes
- Compare files to see if they’re identical

NOTES:
- The tool only works on files, not folders.
- If the file cannot be read, a simple error message will appear.

AUTHOR: [Daniel Rogers]
DATE: [05/12/2025]
LANGUAGE: Python 3
VERSION: 1.0
