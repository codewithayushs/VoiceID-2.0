
from src.embedding import extract_embedding
embedding = extract_embedding("samples/test.wav")
print("Embedding extracted successfully!")
print("Embedding shape:", embedding.shape)
print("First 10 values:", embedding[:10])
print("Vector norm:", embedding.norm().item())
