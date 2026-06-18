#ultiity/data_utility.py
import json

def load_data():
    try:
        with open("storage/users.json", "r") as file:
            data = json.load(file)
    except (FileNotFoundError, json.JSONDecodeError):
        data = {}

    return data


def save_data(data):
    with open("storage/users.json", "w") as file:
        json.dump(data, file, indent=4)