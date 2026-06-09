"""
Simple JSON file-based storage for player data.
For a production bot, swap this out for SQLite or PostgreSQL.
"""

import json
import os
from pathlib import Path

DATA_FILE = Path("data/players.json")

def _load() -> dict:
    if not DATA_FILE.exists():
        DATA_FILE.parent.mkdir(parents=True, exist_ok=True)
        return {}
    with open(DATA_FILE, "r") as f:
        return json.load(f)

def _save(data: dict):
    with open(DATA_FILE, "w") as f:
        json.dump(data, f, indent=2)

def get_player(user_id: int) -> dict:
    data = _load()
    uid = str(user_id)
    if uid not in data:
        data[uid] = {
            "energy": 0,
            "works": 0,
            "deaths": 0,
            "assigned_abnormality": None,
            "on_cooldown": False,
        }
        _save(data)
    return data[uid]

def update_player(user_id: int, **kwargs):
    data = _load()
    uid = str(user_id)
    if uid not in data:
        get_player(user_id)
        data = _load()
    data[uid].update(kwargs)
    _save(data)

def get_leaderboard(top_n: int = 10) -> list:
    data = _load()
    sorted_players = sorted(data.items(), key=lambda x: x[1].get("energy", 0), reverse=True)
    return sorted_players[:top_n]
