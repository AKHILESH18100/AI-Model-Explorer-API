import json
from pathlib import Path

FILE_PATH = Path(__file__).resolve().parent / "ai_models.json"

def load_data() -> list[dict]:
    with open(FILE_PATH, "r", encoding="utf-8") as f:
        return json.load(f)

def save_data(data: list[dict]) -> None:
    with open(FILE_PATH, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=4)