import hashlib
import os

# =======================================
# FILE HASHER
# Creates SHA-256 fingerprints for files
# =======================================

def calculate_hash(file_path):
    """ 
    Calculate SHA-256 hash of file 

    Args:
        file_path: Path to file
    
    Returns:
        Hash string, or None if error
    """
    try:
        # Open in binary mode, it ensures content is read consistently across all file types.
        with open(file_path, "rb") as file:
            # Reading the whole file simplifies hashing; acceptable for typical file sizes.
            file_content = file.read()
            # Calculate and return hash
            return hashlib.sha256(file_content).hexdigest()
    except:
        # Silent failure avoids crashing on unreadable files but may hide underlying issues.
        return None
    
def format_size(size_bytes):
    """ Convert byte count into a human-readable storage size. """
    if size_bytes < 1024:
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

def get_file_extension(file_path):
    """ Return file extension based on name; avoids manuel string parsing """
    return os.path.splitext(file_path)[1]

def main():
    """ Main Interactive loop for hashing files """
    print("=" * 70)
    print(" " * 20 + "FILE HASHER")
    print(" " * 10 + "Create unique fingerprints for files")
    print("=" * 70)
    print()

    hashed_files = [] # Tracks number of processed files; used for summary on exit.

    while True:
        file_path = input("Enter file path (or 'quit' to exit): ").strip()
        
        # Robust exit detection, keeps UX flexible.
        if file_path.lower() in ['quit', 'exit', 'q']:
            print("\n" + "=" * 70)
            print(f"Total files hashed: {len(hashed_files)}")
            print("=" * 70)
            print("Goodbye!")
            break
        
        # Early validation prevents unnecessary file operations later.
        if not os.path.exists(file_path):
            print(f"Error: File '{file_path}' not found")
            print()
            continue

        if not os.path.isfile(file_path):
            # Avoids hashing directories or special filesystem objects.
            print(f"Error: '{file_path}' is not a file")
            print()
            continue

        file_name = os.path.basename(file_path)
        file_size = os.path.getsize(file_path)
        file_ext = get_file_extension(file_path)

        print("Calculating Hash...")
        file_hash = calculate_hash(file_path)

        if file_hash:

            print("\n" + "=" * 70)
            print("FILE INFORMATION")
            print("-" * 70)
            print(f"Name: {file_name}")
            print(f"Path: {file_path}")
            print(f"Type: {file_ext if file_ext else "No Extension"}")
            print(f"Size: {format_size(file_size)}")
            print(f"Hash: {file_hash}")
            print("=" * 70)
            print()

            hashed_files.append(file_name) # Stored for summary; ensures correct count.

        else:
            # Triggered by permmission errors, corrupted files, or I/O failures.
            print("Error: Could not read file")
            print()

if __name__ == "__main__":
    main()
        