
import torch

from src.encryption import (
    encrypt_embedding,
    decrypt_embedding
)

# Generate dummy 192-dimensional embedding
original = torch.randn(192)

print("Original shape:", original.shape)

# Encrypt
encrypted_data, nonce = encrypt_embedding(original)

print("Encryption successful")
print("Encrypted size:", len(encrypted_data), "bytes")
print("Nonce size:", len(nonce), "bytes")

# Decrypt
decrypted = decrypt_embedding(
    encrypted_data,
    nonce
)

print("Decrypted shape:", decrypted.shape)

# Verify original and decrypted data
is_same = torch.equal(original, decrypted)

print("Data integrity:", is_same)

if is_same:
    print("Encryption and decryption successful!")
else:
    print("Test failed!")
