
import os
import base64
import numpy as np
import torch

from pathlib import Path
from dotenv import load_dotenv
from cryptography.hazmat.primitives.ciphers.aead import AESGCM


# Load environment variables
ROOT_DIR = Path(__file__).resolve().parent.parent

load_dotenv(ROOT_DIR / ".env")


# Load encryption key
key_string = os.getenv("VOICEID_ENCRYPTION_KEY")

if not key_string:
    raise ValueError("Encryption key not found in .env")


# Decode Base64 key
KEY = base64.urlsafe_b64decode(key_string)

if len(KEY) != 32:
    raise ValueError("AES-256 requires a 32-byte key")


# Initialize AES-GCM
aesgcm = AESGCM(KEY)


# Encrypt voice embedding
def encrypt_embedding(embedding):

    array = embedding.detach().cpu().numpy()
    array = array.astype(np.float32)

    embedding_bytes = array.tobytes()

    nonce = os.urandom(12)

    encrypted_data = aesgcm.encrypt(
        nonce,
        embedding_bytes,
        None
    )

    return encrypted_data, nonce


# Decrypt voice embedding
def decrypt_embedding(encrypted_data, nonce):

    decrypted_data = aesgcm.decrypt(
        nonce,
        encrypted_data,
        None
    )

    array = np.frombuffer(
        decrypted_data,
        dtype=np.float32
    ).copy()

    return torch.from_numpy(array)
