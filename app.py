# Created by: Justin Sliech
# Created on: 12/3/2026
# Description: Provides a Flask REST API for managing user preferences.


from flask import Flask, request, jsonify
from user_preferences import save_preferences, get_preferences, update_preferences

app = Flask(__name__)


@app.route("/preferences/save", methods=["POST"])
def save_user_preferences():
    """Save preferences for a user."""

    data = request.get_json()

    # Check that the request contains JSON data.
    if not data:
        return jsonify({"error": "Request must contain JSON data"}), 400

    # Check that the required fields are present.
    if "user_id" not in data or "preferences" not in data:
        return jsonify({"error": "Missing required fields"}), 400

    try:
        result = save_preferences(data["user_id"], data["preferences"])

        return jsonify({
            "message": "Preferences saved successfully",
            "preferences": result
        }), 200

    except ValueError as error:
        return jsonify({"error": str(error)}), 400


@app.route("/preferences/get", methods=["POST"])
def retrieve_user_preferences():
    """Retrieve preferences for a user."""

    data = request.get_json()

    # Check that the request contains JSON data.
    if not data:
        return jsonify({"error": "Request must contain JSON data"}), 400

    # Check that the user ID is present.
    if "user_id" not in data:
        return jsonify({"error": "Missing required field: user_id"}), 400

    try:
        result = get_preferences(data["user_id"])

        return jsonify({
            "user_id": data["user_id"],
            "preferences": result
        }), 200

    except ValueError as error:
        return jsonify({"error": str(error)}), 404


@app.route("/preferences/update", methods=["POST"])
def update_user_preferences():
    """Update existing preferences for a user."""

    data = request.get_json()

    # Check that the request contains JSON data.
    if not data:
        return jsonify({"error": "Request must contain JSON data"}), 400

    # Check that the required fields are present.
    if "user_id" not in data or "preferences" not in data:
        return jsonify({"error": "Missing required fields"}), 400

    try:
        result = update_preferences(data["user_id"], data["preferences"])

        return jsonify({
            "message": "Preferences updated successfully",
            "preferences": result
        }), 200

    except ValueError as error:
        return jsonify({"error": str(error)}), 404


if __name__ == "__main__":
    app.run(port=5002, debug=True)
