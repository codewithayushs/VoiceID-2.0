
from src.embedding import extract_embedding
from src.similarity import calculate_similarity

# Extract speaker embeddings
embedding1 = extract_embedding("samples/speaker1a.wav")
embedding2 = extract_embedding("samples/speaker1b.wav")
embedding3 = extract_embedding("samples/speaker2.wav")

# Same speaker comparison
same_score = calculate_similarity(
    embedding1, embedding2
)

# Different speaker comparison
different_score = calculate_similarity(
    embedding1, embedding3
)

print("Same speaker score:", round(same_score, 4))
print("Different speaker score:", round(different_score, 4))
