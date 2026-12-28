
from src.embedding import extract_embedding
from src.similarity import calculate_similarity


def recognize_speaker(registry, audio_file, threshold=0.40):

    if not registry.profiles:
        return "Guest", None

    input_embedding = extract_embedding(audio_file)

    best_profile = None
    best_score = -float("inf")

    for profile_name, profile_embedding in registry.profiles.items():

        score = calculate_similarity(
            input_embedding,
            profile_embedding
        )

        print(f"{profile_name}: {score:.4f}")

        if score > best_score:
            best_score = score
            best_profile = profile_name

    if best_score >= threshold:
        return best_profile, best_score

    return "Guest", best_score
