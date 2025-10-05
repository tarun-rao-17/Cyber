import bcrypt
import os
from cryptography.fernet import Fernet
file="thekey.key"



if not os.path.exists(file):
    with open(file,'wb') as f:
        f.write(Fernet.generate_key())
with open(file,'rb') as f:
    key=f.read()


fernet=Fernet(key)

def hash_password(password):
    return bcrypt.hashpw(password.encode(), bcrypt.gensalt()).decode()

def check_password(password, hashed):
    return bcrypt.checkpw(password.encode(), hashed.encode())

def encrypt_file(file_data):
    return fernet.encrypt(file_data)

def decrypt_file(encrypted_data):
    return fernet.decrypt(encrypted_data)