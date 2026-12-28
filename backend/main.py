
from fastapi import FastAPI, UploadFile, File, HTTPException, Form
from src.registration import SpeakerRegistry
from src.recognition import recognize_speaker
from src.embedding import extract_embedding
from tempfile import TemporaryDirectory
from pathlib import Path
from pydantic import BaseModel, Field

from src.preferences import (
    initialize_preferences,
    save_preferences,
    get_preferences,
    delete_preferences
)


# Initialize FastAPI
app = FastAPI(
    title="VoiceID 2.0",
    description="Personalized AI Voice Assistant",
    version="1.0.0"
)

# Initialize Speaker Registry
registry = SpeakerRegistry()
initialize_preferences()

class PreferenceData(BaseModel):

    favorite_genres: list[str] = Field(
        default_factory=list
    )

    favorite_artists: list[str] = Field(
        default_factory=list
    )

    preferred_languages: list[str] = Field(
        default_factory=list
    )


class PreferenceRequest(PreferenceData):

    profile_name: str = Field(
        min_length=1,
        max_length=100
    )
# Home API
@app.get("/")
def home():
    return {
        "message": "Welcome to VoiceID 2.0",
        "status": "running"
    }


# Health Check API
@app.get("/health")
def health():
    return {"status": "healthy"}


# Audio Validation
def save_audio(file, folder, name):

    suffix = Path(file.filename or "").suffix.lower()

    if suffix not in [".wav", ".flac"]:
        raise HTTPException(
            status_code=400,
            detail="Only WAV and FLAC files are supported"
        )

    audio = file.file.read(10 * 1024 * 1024 + 1)

    if len(audio) > 10 * 1024 * 1024:
        raise HTTPException(
            status_code=413,
            detail="Audio file is too large"
        )

    if not audio:
        raise HTTPException(
            status_code=400,
            detail="Empty audio file"
        )

    audio_path = Path(folder) / f"{name}{suffix}"
    audio_path.write_bytes(audio)

    return str(audio_path)


# Embedding Generation API
@app.post("/embedding")
def generate_embedding(file: UploadFile = File(...)):

    with TemporaryDirectory() as folder:

        audio_path = save_audio(file, folder, "audio")

        try:
            embedding = extract_embedding(audio_path)

        except Exception:
            raise HTTPException(
                status_code=400,
                detail="Audio processing failed"
            )

        return {
            "status": "success",
            "embedding_dimension": embedding.numel(),
            "embedding_norm": round(embedding.norm().item(), 4)
        }


# User Registration API
@app.post("/register")
def register_user(
    profile_name: str = Form(...),
    files: list[UploadFile] = File(...)
):

    profile_name = profile_name.strip()

    if not profile_name:
        raise HTTPException(
            status_code=400,
            detail="Profile name required"
        )

    if profile_name in registry.profiles:
        raise HTTPException(
            status_code=409,
            detail="Profile already exists"
        )

    if not 2 <= len(files) <= 5:
        raise HTTPException(
            status_code=400,
            detail="Upload 2 to 5 voice samples"
        )

    with TemporaryDirectory() as folder:

        audio_paths = []

        for i, file in enumerate(files):

            audio_path = save_audio(
                file,
                folder,
                f"sample_{i}"
            )

            audio_paths.append(audio_path)

        try:
            registry.register(profile_name, audio_paths)

        except Exception:
            raise HTTPException(
                status_code=400,
                detail="Registration failed"
            )

    return {
        "status": "success",
        "profile_name": profile_name,
        "samples_registered": len(files)
    }


# List Registered Profiles API
@app.get("/profiles")
def get_profiles():

    return {
        "total_users": len(registry.profiles),
        "profiles": registry.list_profiles()
    }

# Speaker Recognition API
@app.post("/recognize")
def recognize_user(file: UploadFile = File(...)):

    if not registry.profiles:
        return {
            "status": "success",
            "profile_name": "Guest",
            "similarity_score": None,
            "message": "No registered profiles"
        }

    with TemporaryDirectory() as folder:

        audio_path = save_audio(
            file,
            folder,
            "recognition_audio"
        )

        try:
            profile, score = recognize_speaker(
                registry,
                audio_path,
                threshold=0.50
            )

        except Exception:
            raise HTTPException(
                status_code=400,
                detail="Recognition failed"
            )

        return {
            "status": "success",
            "profile_name": profile,
            "similarity_score": (
                round(score, 4)
                if score is not None
                else None
            ),
            "recognized": profile != "Guest"
        }
@app.delete("/profiles/{profile_name}")
def remove_profile(profile_name: str):

    deleted = registry.delete(profile_name)

    if not deleted:
        raise HTTPException(
            status_code=404,
            detail="Profile not found"
        )

    return {
        "status": "success",
        "message": "Profile deleted successfully",
        "profile_name": profile_name
    }


# Save preferences
@app.post("/preferences")
def create_preferences(data: PreferenceRequest):

    profile_name = data.profile_name.strip()

    try:
        save_preferences(
            profile_name=profile_name,
            genres=data.favorite_genres,
            artists=data.favorite_artists,
            languages=data.preferred_languages
        )

    except ValueError as e:
        raise HTTPException(
            status_code=404,
            detail=str(e)
        )

    return {
        "status": "success",
        "message": "Preferences saved successfully",
        "preferences": get_preferences(profile_name)
    }


# Retrieve preferences
@app.get("/preferences/{profile_name}")
def retrieve_preferences(profile_name: str):

    preferences = get_preferences(profile_name)

    if preferences is None:
        raise HTTPException(
            status_code=404,
            detail="Preferences not found"
        )

    return preferences


# Update preferences
@app.put("/preferences/{profile_name}")
def update_preferences(
    profile_name: str,
    data: PreferenceData
):

    if get_preferences(profile_name) is None:
        raise HTTPException(
            status_code=404,
            detail="Preferences not found"
        )

    try:
        save_preferences(
            profile_name=profile_name,
            genres=data.favorite_genres,
            artists=data.favorite_artists,
            languages=data.preferred_languages
        )

    except ValueError as e:
        raise HTTPException(
            status_code=404,
            detail=str(e)
        )

    return {
        "status": "success",
        "message": "Preferences updated successfully",
        "preferences": get_preferences(profile_name)
    }


# Delete preferences
@app.delete("/preferences/{profile_name}")
def remove_preferences(profile_name: str):

    deleted = delete_preferences(profile_name)

    if not deleted:
        raise HTTPException(
            status_code=404,
            detail="Preferences not found"
        )

    return {
        "status": "success",
        "message": "Preferences deleted successfully"
    }
