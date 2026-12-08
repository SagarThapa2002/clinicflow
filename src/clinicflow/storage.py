import json
from pathlib import Path

def save_patients(path: Path, patients: dict) -> None:
    """wirte the patients dict to a JSON file."""
    with open(path, "w", encoding="utf-8") as f:
        json.dump(patients, f, indent=2)

def load_patients(path: Path) -> dict:
    """ Read patients from a JSON file. 
    Missing file -> return {} (first run, no data yet)
    Corrupt file -> raise ValueError("Data fiel is corrupt")
    """
    if not path.exists():
        return {}

    try:
        with open(path, "r", encoding="utf-8") as f:
            return json.load(f)
    except json.JSONDecodeError as exc:
        raise ValueError("Data file is corrupt") from exc