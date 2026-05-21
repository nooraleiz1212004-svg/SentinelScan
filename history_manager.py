import json
import os

HISTORY_FILE = "scan_history.json"

def save_history(user, action, result):
    history = []
    if os.path.exists(HISTORY_FILE):
        with open(HISTORY_FILE, "r") as f:
            try: history = json.load(f)
            except: history = []
            
    history.append({"user": user, "action": action, "result": result})
    with open(HISTORY_FILE, "w") as f:
        json.dump(history, f)