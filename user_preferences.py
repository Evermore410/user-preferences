# Created by: Justin Sliech
# Created on: 12/3/2026
# Description: Provides functionality for saving, retrieving, and updating user preferences.

import json
import os

PREFERENCES_FILE = "preferences.json"

def load_preferences():
    """Load saved user preferences from the JSON file."""

    # Create an empty JSON file if one does not exist.
    if not os.path.exists(PREFERENCES_FILE):
        with open(PREFERENCES_FILE, "w") as file:
            json.dump({}, file)

    # Read and return the saved preferences.
    with open(PREFERENCES_FILE, "r") as file:
        return json.load(file)

def save_preferences(user_id, preferences):
    """Save preferences for a user."""

    # Validate the user ID and preferences.
    if not user_id:
        raise ValueError("User ID is required.")

    if not isinstance(preferences, dict):
        raise ValueError("Preferences must be a dictionary.")

    # Load exisiting preferences.
    all_preferences = load_preferences()

    # Store the user's preferences.
    all_preferences[str(user_id)] = preferences

    # Save the updated preferences to the JSON file.
    with open(PREFERENCES_FILE, "w") as file:
        json.dump(all_preferences, file, indent=4)

    return all_preferences[str(user_id)]

def get_preferences(user_id):
    """Retrieve saved preferences for a user."""

    # Validate the user ID.
    if not user_id:
        raise ValueError("User ID is required.")

    # Load exisiting preferences.
    all_preferences = load_preferences()

    # Check whether the user has saved preferences.
    if str(user_id) not in all_preferences:
        raise ValueError("No preferences found for this user.")

    return all_preferences[str(user_id)]

def update_preferences(user_id, preferences):
    """Update exisiting preferences for a user."""

    # Validate the user ID and preferences.
    if not user_id:
        raise ValueError("User ID is required.")

    if not isinstance(preferences, dict):
        raise ValueError("Preferences must be a dictionary.")

    # Load exisiting preferences.
    all_preferences = load_preferences()

    # Check whether the user already has preferences.
    if str(user_id) not in all_preferences:
        raise ValueError("No preferences found for this user.")

    # Update the user's exisiting preferences.
    all_preferences[str(user_id)].update(preferences)

    # Save the updated preferences to the JSON file.
    with open(PREFERENCES_FILE, "w") as file:
        json.dump(all_preferences, file, indent=4)

    return all_preferences[str(user_id)]