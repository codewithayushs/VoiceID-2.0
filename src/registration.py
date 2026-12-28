
import torch
import torch.nn.functional as F

from src.embedding import extract_embedding

from src.database import (
    initialize_database,
    save_profile,
    load_profiles,
    delete_profile
)


class SpeakerRegistry:

    def __init__(self):

        initialize_database()

        self.profiles = load_profiles()

        print(
            f"{len(self.profiles)} profiles loaded from database"
        )


    def register(self, profile_name, audio_files):

        profile_name = profile_name.strip()

        if not profile_name:
            raise ValueError("Profile name required")

        if profile_name.lower() == "guest":
            raise ValueError("Guest is a reserved profile name")

        if profile_name in self.profiles:
            raise ValueError("Profile already exists")

        if not audio_files:
            raise ValueError("Audio samples required")

        # Extract embeddings
        embeddings = [
            extract_embedding(file)
            for file in audio_files
        ]

        # Calculate mean embedding
        profile_embedding = torch.stack(
            embeddings
        ).mean(dim=0)

        # Normalize embedding
        profile_embedding = F.normalize(
            profile_embedding,
            p=2,
            dim=0
        )

        # Save encrypted embedding to database
        user_id = save_profile(
            profile_name,
            profile_embedding
        )

        # Update RAM registry
        self.profiles[profile_name] = profile_embedding

        print(f"Profile '{profile_name}' registered")

        return user_id


    def delete(self, profile_name):

        deleted = delete_profile(profile_name)

        if deleted:

            self.profiles.pop(profile_name, None)

            print("Profile deleted successfully")

            return True

        print("Profile not found")

        return False


    def list_profiles(self):

        return list(self.profiles.keys())
