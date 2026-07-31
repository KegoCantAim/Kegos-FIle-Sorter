import json
import os

SETTINGS_FILE = "seetings.json"

DEFAULT_SETTINGS = {
    "interval_minutes": 60,
    "folder": None,
    "run_on_startup": False,
    "enabled": True,
}

def load_settings ():
    """Read settings.json, or create it if missing"""
    if not os.path.exists(SETTINGS_FILE):
        save_settings(DEFAULT_SETTINGS)
        return DEFAULT_SETTINGS
    try:
        with open(SETTINGS_FILE, "r") as f:
            return json.load(f)
    except (json.JSONDecodeError, IOError):
        save_settings(DEFAULT_SETTINGS)
        return DEFAULT_SETTINGS

def save_settings(settings):
    """Write settings to settings.json"""
    with open(SETTINGS_FILE, "w") as f:
        json.dump(settings, f, indent=4)

def update_setting(key,value):
    """Conveniecne: change one setting and save"""
    settings = load_settings
    settings[key] = value
    save_settings(settings)
    return settings