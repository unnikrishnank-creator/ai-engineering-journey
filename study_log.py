"""
Day 2+3 Milestone: Python Study Log
- Stores study sessions as a list of dictionaries (date, topic, minutes).
- Calculates weekly total minutes using a reusable function.
- Persists and reloads data via JSON (json.dump / json.load).
- Handles missing files gracefully with try/except FileNotFoundError.
"""

import json

FILE_NAME = "study_log.json"


# Function to sum study minutes across all session dictionaries
def calculate_total(session_list):
    return sum(item["minutes"] for item in session_list)


# Load sessions from JSON; fall back to an empty list if the file is missing
def load_sessions(filename):
    try:
        with open(filename, "r") as file:
            return json.load(file)
    except FileNotFoundError:
        print(f"Notice: '{filename}' not found. Starting with an empty log.")
        return []


# Save the list of session dictionaries to a formatted JSON file
def save_sessions(filename, session_list):
    with open(filename, "w") as file:
        json.dump(session_list, file, indent=4)


# 1. Load existing log data (safely returns [] on first run or if file is renamed)
sessions = load_sessions(FILE_NAME)

# 2. Seed initial study sessions if no log exists yet, then save to JSON
if not sessions:
    sessions = [
        {"date": "24 Dec", "topic": "Python setup & basics", "minutes": 60},
        {"date": "25 Dec", "topic": "Lists and dictionaries", "minutes": 45},
        {"date": "26 Dec", "topic": "JSON & file handling", "minutes": 60},
        {"date": "27 Dec", "topic": "Review & practice", "minutes": 90},
        {"date": "28 Dec", "topic": "Final project", "minutes": 120},
    ]
    save_sessions(FILE_NAME, sessions)

# 3. Display each session and print the weekly total from the loaded data
for item in sessions:
    print(f"{item['date']} | {item['topic']} ({item['minutes']} min)")

print(f"\nWeekly Total: {calculate_total(sessions)} minutes")
