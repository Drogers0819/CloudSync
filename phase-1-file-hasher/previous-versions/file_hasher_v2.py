import hashlib

print("=== File Hasher Version 2 ===")
print("This program creates a unique fingerprint for any file")
print()

file_path = input("Enter file path here: ")

try:
    with open(file_path, "rb") as file:
        file_content = file.read()

        file_hash = hashlib.sha256(file_content).hexdigest()

        print("\n--- Results ---")
        print(f"File: {file_path}")
        print(f"Hash: {file_hash}")
        print("\nThis is the file's unqiue fingerprint!")
except FileNotFoundError:
    print(f"\nError: Could not find file {file_path}")
    print("Make sure:")
    print("- File exists")
    print("- The path is correct")
    print("- You spelled the name correctly")

except PermissionError:
    print(f"\nError: Permission denied for {file_path}")
    print("You don't have permission to read this file")

except Exception as e:
    print("\nError: Something went wrong")
    print(f"Details: {e}")