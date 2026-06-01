# ADVANCED-ENCRYPTION-TOOL

*COMPANY *: CODTECH IT SOLUTIONS

*NAME *: UDIT SINGH

*INTERN ID *: CTIS9420

*DOMAIN *: CYBER SECURITY AND ETHICAL HACKING

*DURATION *: 4 WEEEKS

*MENTOR *: NEELA SANTOSH KUMAR

# What is this project?
This is a Python-based file encryption tool that lets you lock and unlock any file using a password. It uses AES-256 encryption, which is one of the most powerful and trusted encryption methods in the world. Governments, banks, and security professionals use AES-256 to protect sensitive data. This tool brings that same level of protection to your everyday files in a simple, easy to use program.
Whether you want to protect personal documents, sensitive text files, images, or any other file on your computer, this tool makes it easy. Just enter the file path and a password, and your file is locked. No one can open it without the exact same password.

# Why was this built?
This project was built as part of a Cybersecurity Internship at CODTECH IT SOLUTIONS. The goal was to understand how real world encryption works and implement it from scratch using Python. Instead of just reading about encryption theory, this project puts it into practice by building a working tool that actually encrypts and decrypts files securely.

# How does it work?
The tool has two main functions — encrypt and decrypt.

@ Encrypting a file:
When you choose to encrypt a file, the tool first reads the file as raw bytes. Then it generates a random salt and a random IV (Initialization Vector). These are random values generated fresh every single time, which means even if you encrypt the same file twice with the same password, the output will be different both times. This makes it much harder for attackers to crack.
Next, your password is passed through PBKDF2, which is a key derivation function. It runs your password through a hashing process 100,000 times to produce a strong 256-bit encryption key. This makes brute force attacks extremely slow and difficult.
Using that key, the file is encrypted with AES in CBC mode. The final encrypted file contains the salt, the IV, and the encrypted data all combined together. This is saved as a new file with a .enc extension.

@ Decrypting a file:
When you want to decrypt, the tool reads the .enc file and separates the salt, IV, and encrypted data. It uses your password and the stored salt to recreate the exact same key. Then it decrypts the data and removes the padding to restore your original file exactly as it was.

# Features

AES-256 encryption — the strongest symmetric encryption standard available
PBKDF2 key derivation with 100,000 iterations for strong password protection
Random salt and IV generated every time for maximum security
Works on any file type — text, images, PDFs, and more
Clean and simple menu driven interface
Proper error handling for wrong passwords, missing files, and wrong extensions
Password input is hidden while typing using getpass


# Requirements
Make sure you have Python 3 installed. Then install the required library:
pip install pycryptodome


# Output

Output 1 :

<img width="1198" height="279" alt="Image" src="https://github.com/user-attachments/assets/f9685dd4-c373-40b2-a77b-1ba59448249c" />

Output 2:

<img width="1210" height="270" alt="Image" src="https://github.com/user-attachments/assets/e343fa95-e7f6-4baa-b988-0ac603315ad1" />
