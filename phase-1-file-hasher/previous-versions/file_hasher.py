import hashlib

print("=== File Hasher ===")
print("This program creates a unique fingerprint for any file")
print()

file_path = input("Enter the file path: ")

with open(file_path, "rb") as file:
    file_content = file.read()
    file_hash = hashlib.sha256(file_content).hexdigest()
    print("\n--- Result ---")
    print(f"File: {file_path}")
    print(f"Hash: {file_hash}") 