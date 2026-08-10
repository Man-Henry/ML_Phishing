import json
import base64
import keyring
from pathlib import Path
from cryptography.fernet import Fernet
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
import os

class EncryptionManager:
    """Manages encryption and decryption of sensitive files using Fernet and OS keyring."""
    
    SERVICE_NAME = "PhishingDetectionSuite"
    KEY_NAME = "oauth_token_key"
    
    @classmethod
    def _get_or_create_key(cls) -> bytes:
        """Retrieve the encryption key from Keyring or create a new one."""
        key_str = keyring.get_password(cls.SERVICE_NAME, cls.KEY_NAME)
        if not key_str:
            # Generate a new Fernet key
            key_bytes = Fernet.generate_key()
            key_str = key_bytes.decode('utf-8')
            keyring.set_password(cls.SERVICE_NAME, cls.KEY_NAME, key_str)
        else:
            key_bytes = key_str.encode('utf-8')
            
        return key_bytes

    @classmethod
    def save_encrypted_json(cls, data: dict, file_path: str | Path) -> None:
        """Encrypt a dictionary and save it to a file."""
        key = cls._get_or_create_key()
        f = Fernet(key)
        
        json_data = json.dumps(data).encode('utf-8')
        encrypted_data = f.encrypt(json_data)
        
        path = Path(file_path)
        # Ensure parent directory exists
        path.parent.mkdir(parents=True, exist_ok=True)
        
        with open(path, 'wb') as file:
            file.write(encrypted_data)
            
        # Clean up any unencrypted version if it exists
        unencrypted_path = path.with_suffix('')
        if unencrypted_path.exists() and unencrypted_path.suffix == '.json':
            os.remove(unencrypted_path)

    @classmethod
    def load_encrypted_json(cls, file_path: str | Path) -> dict:
        """Load and decrypt a JSON file into a dictionary."""
        path = Path(file_path)
        if not path.exists():
            raise FileNotFoundError(f"Encrypted file not found: {path}")
            
        key = cls._get_or_create_key()
        f = Fernet(key)
        
        with open(path, 'rb') as file:
            encrypted_data = file.read()
            
        try:
            decrypted_data = f.decrypt(encrypted_data)
            return json.loads(decrypted_data.decode('utf-8'))
        except Exception as e:
            raise ValueError(f"Failed to decrypt file. Key might be missing or invalid: {str(e)}")
