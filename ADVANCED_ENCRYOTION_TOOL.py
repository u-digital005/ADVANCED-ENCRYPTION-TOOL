from Crypto.Cipher import AES
from Crypto.Protocol.KDF import PBKDF2
from Crypto.Random import get_random_bytes
from Crypto.Util.Padding import pad, unpad
import os
import getpass
KEY_SIZE   = 32
SALT_SIZE  = 16
IV_SIZE    = 16
ITERATIONS = 100000
BLOCK_SIZE = 16
def generate_key(password, salt):
    key = PBKDF2(password, salt, dkLen=KEY_SIZE, count=ITERATIONS)
    return key
def encrypt_file(file_path, password):
    if not os.path.exists(file_path):
        print(f"Error: File not found -> '{file_path}'")
        return
    try:
        with open(file_path, 'rb') as f:
            plaintext = f.read()
        salt       = get_random_bytes(SALT_SIZE)
        key        = generate_key(password, salt)
        iv         = get_random_bytes(IV_SIZE)
        cipher     = AES.new(key, AES.MODE_CBC, iv)
        ciphertext = cipher.encrypt(pad(plaintext, BLOCK_SIZE))
        output_path = file_path + '.enc'
        with open(output_path, 'wb') as f:
            f.write(salt + iv + ciphertext)
        print(f"File encrypted successfully: {output_path}")
    except Exception as e:
        print(f"Encryption failed: {e}")
def decrypt_file(file_path, password):
    if not os.path.exists(file_path):
        print(f"Error: File not found -> '{file_path}'")
        return
    if not file_path.endswith('.enc'):
        print("Error: File must have a '.enc' extension.")
        return
    try:
        with open(file_path, 'rb') as f:
            data = f.read()
        salt       = data[:SALT_SIZE]
        iv         = data[SALT_SIZE:SALT_SIZE + IV_SIZE]
        ciphertext = data[SALT_SIZE + IV_SIZE:]
        key    = generate_key(password, salt)
        cipher = AES.new(key, AES.MODE_CBC, iv)
        try:
            plaintext = unpad(cipher.decrypt(ciphertext), BLOCK_SIZE)
        except ValueError:
            print("Decryption failed: Wrong password or corrupted file.")
            return
        output_path = file_path.removesuffix('.enc')
        with open(output_path, 'wb') as f:
            f.write(plaintext)
        print(f"File decrypted successfully: {output_path}")
    except Exception as e:
        print(f"Decryption failed: {e}")
def main():
    print("=" * 45)
    print("   AES-256 File Encryption Tool")
    print("=" * 45)
    print("1. Encrypt a file")
    print("2. Decrypt a file")
    print("3. Exit")
    choice = input("\nChoose option (1/2/3): ").strip()
    if choice == '1':
        path = input("Enter file path to encrypt: ").strip()
        pwd  = getpass.getpass("Enter password: ").encode()
        encrypt_file(path, pwd)
    elif choice == '2':
        path = input("Enter .enc file path to decrypt: ").strip()
        pwd  = getpass.getpass("Enter password: ").encode()
        decrypt_file(path, pwd)
    elif choice == '3':
        print("Goodbye! Stay secure.")
    else:
        print("Invalid choice! Please enter 1, 2, or 3.")
if __name__ == '__main__':
    main()