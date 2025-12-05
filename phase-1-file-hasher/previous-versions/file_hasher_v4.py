import hashlib
import os

def format_size(size_bytes):
    """Convert bytes to human-readable format"""
    if size_bytes < 1045:
        return f"{size_bytes} bytes"
    elif size_bytes < 1024 * 1024:
        kb = size_bytes / 1024
        return f"{kb:.2f} KB"
    elif size_bytes < 1024 * 1024 * 1024:
        mb = size_bytes / (1024 * 1024)
        return f"{mb:.2f} MB"
    else:
        gb = size_bytes / (1024 * 1024 * 1024)
        return f"{gb:.2f} GB"
    
print("=== File Hasher V4 ===")
print()

file_path = input("Enter file path: ")

try:
    if not os.path.exists(file_path):
        print(f"File: {file_path} does not exist")
    elif not os.path.isfile(file_path):
        print(f"{file_path} is not a file")
    else:
        file_size = os.path.getsize(file_path)
        file_name = os.path.basename(file_path)

        print("Calculating Hash .....")
        with open(file_path, "rb") as file:
            file_content = file.read()
            file_hash = hashlib.sha256(file_content).hexdigest()

            print("\n" + "=" * 60)
            print("File Information")
            print("=" * 60)
            print(f"Name: {file_name}")
            print(f"Path: {file_path}")
            print(f"Size: {format_size(file_size)}")
            print(f"Hash: {file_hash}")
            print("=" * 60)

except Exception as e:
    print(f"Error: {e}")