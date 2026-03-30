import hashlib

def calculate_hash(file_path):
    sha256 = hashlib.sha256()

    try:
        with open(file_path, 'rb') as file:
            while True:
                data = file.read(4096)
                if not data:
                    break
                sha256.update(data)

        return sha256.hexdigest()

    except FileNotFoundError:
        return None


file_path = input("Enter the file path: ")

original_hash = calculate_hash(file_path)

if original_hash is None:
    print("File not found!")
else:
    print("Original Hash:", original_hash)

    input("\nPress Enter after modifying the file to check integrity...")

    new_hash = calculate_hash(file_path)

    print("New Hash:", new_hash)

    if original_hash == new_hash:
        print("\nFile Integrity Maintained: File has not changed.")
    else:
        print("\nWarning: File has been modified!")