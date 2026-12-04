
'''
This file will be used to store all data, so any data that is saved 
will not be deleted when you close the app.

and yes, I wrote this entire thing myself. This took me a bit to understand at first,
but I figured it out eventually.
'''

import json
import os
from datetime import date

APP_DIRECTORY = os.path.join(os.getenv("APPDATA", os.path.expanduser("~")), "Lift_Tracker")
DATA_FILE = os.path.join(APP_DIRECTORY, "saved_data.json")

def default_data():
    return {"Squat": [], "Bench": [], "Deadlift": [], } # will add more in the future, for now just this.

def load_data():
    try:
        with open(DATA_FILE, "r", encoding="utf-8") as f:
            data = json.load(f)
    except (FileNotFoundError, json.JSONDecodeError):
        return default_data()
    for lift in default_data():
        data.setdefault(lift, [])
    return data

def save_formatted(lift, weight):
    DATA[lift].append({"weight": weight, "date": date.today().isoformat()})
    save_data()

def save_data():
    os.makedirs(APP_DIRECTORY, exist_ok=True)
    tmp = DATA_FILE + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        json.dump(DATA, f, indent=2)
    os.replace(tmp, DATA_FILE)

DATA = load_data() # I know constants shouldnt be at the bottom, but this is here 
#because it will help me access it anywhere.