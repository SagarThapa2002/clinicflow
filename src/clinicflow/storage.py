import csv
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

def export_patients_csv(path: Path, patients: dict) -> None:
    with open(path, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["patient_id", "name", "age"])
        for patient_id, info in patients.items():
            writer.writerow([patient_id, info["name"], info["age"]])