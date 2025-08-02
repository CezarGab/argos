from Crypto.Cipher import AES
from Crypto.Util.Padding import pad, unpad
from Crypto.Random import get_random_bytes
import base64
import hashlib
import os
from Crypto.Random import get_random_bytes
import base64
import json

class CryptographyService():
    def __init__(self):
        self.get_or_generate_private_key()
    
    def get_or_generate_private_key(self) -> None:
        """
        Retrieves or generates a private key in ".secrets/private_keys.json"
        If the private key was already generated, it reads the key from the file.
        """
        if not os.path.exists('.secrets/private_keys.json'):
            try:
                with open('.secrets/private_keys.json', 'r') as f:
                    keys = json.load(f)
                self.key = base64.urlsafe_b64decode(keys["cryptography_service_key"])
            except FileNotFoundError:
                self.key = get_random_bytes(16)
                os.makedirs('.secrets', exist_ok=True)
                with open('.secrets/private_keys.json', 'w') as f:
                    f.write('{{"cryptography_service_key": "{}"}}'.format(base64.urlsafe_b64encode(self.key).decode()))
        else:
            with open('.secrets/private_keys.json', 'r') as f:
                keys = json.load(f)
            self.key = base64.urlsafe_b64decode(keys["cryptography_service_key"])
                
    def encrypt_id(self, id: int) -> str:
        cipher = AES.new(self.key, AES.MODE_CBC)
        padded_id = pad(str(id).encode(), AES.block_size)
        encrypted = cipher.encrypt(padded_id)
        data = cipher.iv + encrypted
        return base64.urlsafe_b64encode(data).decode()

    def decrypt_id(self, encrypted_id: str) -> int:
        data = base64.urlsafe_b64decode(encrypted_id)
        iv, encrypted = data[:16], data[16:]
        cipher = AES.new(self.key, AES.MODE_CBC, iv)
        decrypted = cipher.decrypt(encrypted)
        unpadded_id = unpad(decrypted, AES.block_size)
        return int(unpadded_id.decode())