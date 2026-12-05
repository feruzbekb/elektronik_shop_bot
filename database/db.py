import json
import os


def read_json(file_path, default_data):
    if not os.path.exists(file_path):
        write_json(file_path, default_data)
        return default_data
    with open(file_path, "r", encoding="utf-8") as file:
        try:
            return json.load(file)
        except json.JSONDecodeError:
            return default_data


def write_json(file_path, data):
    with open(file_path, "w", encoding="utf-8") as file:
        json.dump(data, file, indent=4, ensure_ascii=False)