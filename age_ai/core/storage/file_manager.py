import os
import json
from datetime import datetime

BASE_STORAGE = "storage/students"

def get_student_path(student_id):
    path = os.path.join(BASE_STORAGE, f"student_{student_id}")
    os.makedirs(path, exist_ok=True)
    return path


def load_json(student_id, filename, default):
    path = os.path.join(get_student_path(student_id), filename)
    if not os.path.exists(path):
        return default
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)


def save_json(student_id, filename, data):
    path = os.path.join(get_student_path(student_id), filename)
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2)


def append_submission(student_id, submission_data):
    submissions = load_json(student_id, "submissions.json", [])
    submissions.append(submission_data)
    save_json(student_id, "submissions.json", submissions)
