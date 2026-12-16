import hashlib
import hmac
import secrets

def hash_password(password: str) -> str:
    salt = secrets.token_hex(16)

def verify_password(password: str, hash:str) -> bool:
    pass