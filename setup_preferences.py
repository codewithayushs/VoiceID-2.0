
from src.preferences import (
    initialize_preferences,
    save_preferences,
    get_preferences
)

initialize_preferences()

name = input("Enter registered profile name: ").strip()

save_preferences(
    profile_name=name,
    genres=["Desi Hip Hop", "Rap"],
    artists=["Seedhe Maut", "KR$NA"],
    languages=["Hindi", "English"]
)

print(get_preferences(name))
