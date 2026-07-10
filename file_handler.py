"""
file_handler.py
----------------
Generic, reusable functions for loading and saving data to JSON files.
This module is used by patient.py, doctor.py, and appointment.py so that
every part of the system stores and retrieves data in the same way.
"""

import json
import os


def load_data(file_path):
    """
    Load a list of records (dictionaries) from a JSON file.

    - If the file does not exist, it is created with an empty list.
    - If the file exists but is empty or corrupted, an empty list is
      returned instead of crashing the program.

    Parameters:
        file_path (str): Path to the JSON file.

    Returns:
        list: List of dictionaries loaded from the file.
    """
    try:
        # Make sure the parent directory (e.g. "data/") exists.
        directory = os.path.dirname(file_path)
        if directory and not os.path.exists(directory):
            os.makedirs(directory, exist_ok=True)

        # If the file does not exist yet, create it with an empty list.
        if not os.path.exists(file_path):
            with open(file_path, "w", encoding="utf-8") as file:
                json.dump([], file)
            return []

        # Read the existing file.
        with open(file_path, "r", encoding="utf-8") as file:
            content = file.read().strip()
            if not content:
                # File exists but is empty.
                return []
            return json.loads(content)

    except (json.JSONDecodeError, IOError) as error:
        # If the file is corrupted or unreadable, warn the user and
        # return an empty list so the program can keep running.
        print(f"[Warning] Could not read '{file_path}': {error}")
        return []


def save_data(file_path, data):
    """
    Save a list of records (dictionaries) to a JSON file.

    Parameters:
        file_path (str): Path to the JSON file.
        data (list): List of dictionaries to save.

    Returns:
        bool: True if the save was successful, False otherwise.
    """
    try:
        directory = os.path.dirname(file_path)
        if directory and not os.path.exists(directory):
            os.makedirs(directory, exist_ok=True)

        with open(file_path, "w", encoding="utf-8") as file:
            # indent=4 makes the JSON file human-readable.
            json.dump(data, file, indent=4)
        return True

    except IOError as error:
        print(f"[Error] Could not save data to '{file_path}': {error}")
        return False
