import hashlib
import os

print("=== File Hasher V3 ===")
print()

file_path = input("Enter file path here: ")

try:
    if not os.path.exists(file_path):
        print(f"File {file_path} does not exist")
    
    elif not os.path.isfile(file_path):
        print(f"{file_path} is not a file (might be a folder)")
    
    else:
        file_size = os.path.getsize(file_path)
        file_name = os.path.basename(file_path)

        with open(file_path, "rb") as file:
            file_content = file.read()
            file_hash = hashlib.sha256(file_content).hexdigest()

            print("\n" + "=" * 60)
            print("FILE INFORMAION")
            print("=" * 60)
            print(f"Name: {file_name}")
            print(f"Path: {file_path}")
            print(f"Size: {file_size} bytes")
            print(f"Hash: {file_hash}")
            print("=" * 60)
except Exception as e:
    print(f"Error: {e}")     