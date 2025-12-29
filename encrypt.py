import sys
from crypto_utils import encrypt_file, decrypt_file

if len(sys.argv) != 4:
    print("Usage: python encrypt.py <encrypt/decrypt> <file> <password>")
    sys.exit(1)

action = sys.argv[1]
file_path = sys.argv[2]
password = sys.argv[3]

if action == "encrypt":
    encrypt_file(file_path, password)
    print("File encrypted")
elif action == "decrypt":
    decrypt_file(file_path, password)
    print("File decrypted")
else:
    print("Invalid action")
