# Simple File Encryption Tool

## About

This project is a basic command line file encryption tool written in Python.  
It allows users to encrypt and decrypt files using a password.

The goal of this project was to understand basic cryptographic concepts and file handling.

## Rules

- Works only with files, not folders
- Password must be the same for encryption and decryption
- Encrypted files are saved with a `.enc` extension
- Original file is not deleted automatically

## Usage

Install dependencies:
pip install -r requirements.txt

Encrypt a file:
python encrypt.py encrypt example.txt mypassword

Decrypt a file:
python encrypt.py decrypt example.txt.enc mypassword

## Output

- Encrypted file: example.txt.enc
- Decrypted file: example.txt

## Limitations

- No password validation
- No error handling for wrong passwords
- Not intended for production use
