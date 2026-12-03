# Created by: Justin Sliech
# Created on: 12/3/2026
# Description: Tests the User Preferences REST API.


import requests


BASE_URL = "http://127.0.0.1:5002"


# Test saving user preferences.
def test_save_preferences():
    response = requests.post(
        f"{BASE_URL}/preferences/save",
        json={
            "user_id": 1,
            "preferences": {
                "favorite_cuisine": "Italian",
                "diet": "vegetarian"
            }
        }
    )

    print("\n--- SAVE PREFERENCES TEST ---")
    print("Status:", response.status_code)
    print("Response:", response.json())

    assert response.status_code == 200
    assert response.json()["preferences"]["favorite_cuisine"] == "Italian"


# Test retrieving user preferences.
def test_get_preferences():
    response = requests.post(
        f"{BASE_URL}/preferences/get",
        json={"user_id": 1}
    )

    print("\n--- GET PREFERENCES TEST ---")
    print("Status:", response.status_code)
    print("Response:", response.json())

    assert response.status_code == 200
    assert response.json()["preferences"]["diet"] == "vegetarian"


# Test updating user preferences.
def test_update_preferences():
    response = requests.post(
        f"{BASE_URL}/preferences/update",
        json={
            "user_id": 1,
            "preferences": {
                "diet": "vegan"
            }
        }
    )

    print("\n--- UPDATE PREFERENCES TEST ---")
    print("Status:", response.status_code)
    print("Response:", response.json())

    assert response.status_code == 200
    assert response.json()["preferences"]["diet"] == "vegan"
    assert response.json()["preferences"]["favorite_cuisine"] == "Italian"


# Test retrieving preferences for a nonexistent user.
def test_missing_user():
    response = requests.post(
        f"{BASE_URL}/preferences/get",
        json={"user_id": 999}
    )

    print("\n--- MISSING USER TEST ---")
    print("Status:", response.status_code)
    print("Response:", response.json())

    assert response.status_code == 404


# Test submitting a request without required fields.
def test_missing_fields():
    response = requests.post(
        f"{BASE_URL}/preferences/save",
        json={"user_id": 1}
    )

    print("\n--- MISSING FIELDS TEST ---")
    print("Status:", response.status_code)
    print("Response:", response.json())

    assert response.status_code == 400


# Run all tests.
if __name__ == "__main__":
    try:
        test_save_preferences()
        test_get_preferences()
        test_update_preferences()
        test_missing_user()
        test_missing_fields()

        print("\nAll tests passed!")

    except AssertionError:
        print("\nA test failed!")

    except requests.exceptions.ConnectionError:
        print("\nCould not connect to the Flask server.")
        print("Make sure app.py is running.")
