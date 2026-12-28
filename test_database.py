
import torch
import uuid

from src.database import (
    initialize_database,
    save_profile,
    load_profiles,
    list_profiles,
    delete_profile
)


# Initialize database
initialize_database()

print("Database initialized successfully")


# Create dummy embedding
embedding = torch.randn(192)

# Unique test profile name
profile_name = "Test_User_" + uuid.uuid4().hex[:8]


# Save profile
user_id = save_profile(
    profile_name,
    embedding
)

print("Profile saved successfully")
print("User ID:", user_id)


# List profiles
print("Registered profiles:", list_profiles())


# Load and decrypt profile
profiles = load_profiles()

loaded_embedding = profiles[profile_name]

print("Loaded shape:", loaded_embedding.shape)


# Verify data integrity
print(
    "Data integrity:",
    torch.equal(embedding, loaded_embedding)
)


# Delete test profile
deleted = delete_profile(profile_name)

print("Profile deleted:", deleted)

print("Remaining profiles:", list_profiles())
