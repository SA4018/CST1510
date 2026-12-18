# week9_hashing_basics.py
# I was confused at first why we hash passwords instead of encrypt them!
import hashlib

# same password always gives the same hash
print(hashlib.sha256(b"password123").hexdigest())
print(hashlib.sha256(b"password123").hexdigest())

# even one tiny change makes the whole hash completely different!
print(hashlib.sha256(b"password123").hexdigest())
print(hashlib.sha256(b"password124").hexdigest())
# week9_bcrypt_hash.py
# had to remember to .encode() to bytes otherwise bcrypt broke!
import bcrypt

password = "correct-horse-battery-staple"
password_bytes = password.encode("utf-8")

salt = bcrypt.gensalt()
hashed = bcrypt.hashpw(password_bytes, salt)
print(hashed.decode("utf-8"))

# checking if the password matches
print(bcrypt.checkpw(b"correct-horse-battery-staple", hashed))
print(bcrypt.checkpw(b"wrong-password", hashed))
# week9_register_login.py
# making a simple register and login system
import bcrypt
import os

def username_exists(username, path="users.txt"):
    if not os.path.exists(path):
        return False
    with open(path) as f:
        for line in f:
            stored_username, _ = line.strip().split(",", 1)
            if stored_username == username:
                return True
    return False

def register_user(username, password, path="users.txt"):
    if username_exists(username, path):
        return False, "That username is already taken."
    hashed = bcrypt.hashpw(password.encode("utf-8"), bcrypt.gensalt())
    with open(path, "a") as f:
        f.write(f"{username},{hashed.decode('utf-8')}\n")
    return True, "Registered successfully."

def login_user(username, password, path="users.txt"):
    if not os.path.exists(path):
        return False, "No users registered yet."
    with open(path) as f:
        for line in f:
            stored_username, stored_hash = line.strip().split(",", 1)
            if stored_username == username:
                if bcrypt.checkpw(password.encode("utf-8"), stored_hash.encode("utf-8")):
                    return True, "Login successful."
                else:
                    return False, "Wrong password."
    return False, "Username not found."