
from src.database import (
    initialize_database,
    list_profiles
)

from src.preferences import (
    initialize_preferences,
    save_preferences,
    get_preferences
)


initialize_database()
initialize_preferences()

print("Preferences table initialized")

profiles = list_profiles()

print("Available profiles:", profiles)

if not profiles:

    print("Register a profile first using Swagger UI")

else:

    profile_name = input("Enter profile name: ").strip()

    if profile_name not in profiles:

        print("Profile not found")

    else:

        save_preferences(
            profile_name=profile_name,
            genres=["Desi Hip Hop", "Rap"],
            artists=["Seedhe Maut", "KR$NA"],
            languages=["Hindi", "English"]
        )

        print("Preferences saved successfully")

        preferences = get_preferences(profile_name)

        print("\nUser Preferences:")

        for key, value in preferences.items():
            print(f"{key}: {value}")
