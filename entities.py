import os
import bcrypt
from bson.binary import Binary
from typing import Dict, Any, List, Optional
from itertools import cycle

def initialize_users(users_collection) -> None:
    """
    Initializes default users in the database if they don't exist.
    Adds missing fields to existing users.
    """
    default_key = os.getenv("CRIPTO_KEY", "a2b3")
    for user_id in ['Alice', 'Bob']:
        user_record = users_collection.find_one({'userID': user_id})
        if user_record is None:
            # Insert new user with crypto_key and salt
            salt = bcrypt.gensalt()
            users_collection.insert_one({
                'userID': user_id,
                'criptoKey': default_key,
                'salt': Binary(salt)
            })
        else:
            # Update existing user to add 'criptoKey' and 'salt' if missing
            update_fields = {}
            if 'criptoKey' not in user_record:
                update_fields['criptoKey'] = default_key
            if 'salt' not in user_record:
                salt = bcrypt.gensalt()
                update_fields['salt'] = Binary(salt)
            
            if update_fields:
                users_collection.update_one(
                    {'userID': user_id},
                    {'$set': update_fields}
                )

def generate_key(password: str, user_record: Dict[str, Any]) -> bytes:
    """
    Generates a 32-byte key using bcrypt KDF.
    """
    salt = user_record.get('salt')
    if not salt:
        raise ValueError("User record does not contain a salt.")
        
    if isinstance(salt, str):
        salt = salt.encode('utf-8')
    
    password_bytes = password.encode('utf-8')
    
    # Use bcrypt.kdf to derive a key
    return bcrypt.kdf(
        password=password_bytes,
        salt=salt,
        desired_key_bytes=32,
        rounds=100
    )

def xor_encrypt(message: str, key: bytes) -> bytes:
    """
    Encrypts a message using a simple XOR cipher with a given key.
    Uses itertools.cycle for better performance with large messages.
    """
    message_bytes = message.encode('utf-8')
    return bytes([b ^ k for b, k in zip(message_bytes, cycle(key))])


def xor_decrypt(encrypted_message: bytes, key: bytes) -> str:
    """
    Decrypts an encrypted byte sequence using a XOR cipher.
    """
    decrypted_bytes = bytes([b ^ k for b, k in zip(encrypted_message, cycle(key))])
    return decrypted_bytes.decode('utf-8')