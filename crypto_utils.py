from cryptography.fernet import Fernet
import base64
import hashlib

def generate_key(password):
    hashed = hashlib.sha256(password.encode()).digest()
    return base64.urlsafe_b64encode(hashed)

def encrypt_file(file_path, password):
    key = generate_key(password)
    fernet = Fernet(key)

    with open(file_path, "rb") as f:
        data = f.read()

    encrypted = fernet.encrypt(data)

    with open(file_path + ".enc", "wb") as f:
        f.write(encrypted)

def decrypt_file(file_path, password):
    key = generate_key(password)
    fernet = Fernet(key)

    with open(file_path, "rb") as f:
        data = f.read()

    decrypted = fernet.decrypt(data)

    original_name = file_path.replace(".enc", "")
    with open(original_name, "wb") as f:
        f.write(decrypted)
