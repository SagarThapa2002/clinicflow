import csv
import json
from pathlib import Path
from clinicflow.models import Patient

def save_patients(path: Path, patients: dict) -> None:
    data = {pid: p.to_dict() for pid, p in patients.items()}
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2)

def load_patients(path: Path) -> dict:
    if not path.exists():
        return {}

    try:
        with open(path, "r", encoding="utf-8") as f:
            raw = json.load(f)
        
    except json.JSONDecodeError as exc:
        raise ValueError("Data file is corrupt") from exc

    try:
        return {pid: Patient.from_dict(d) for pid, d in raw.items()}
    except (KeyError, TypeError, ValueError) as exc:
        raise ValueError("Data file is corrupt") from exc
    
def export_patients_csv(path: Path, patients: dict) -> None:
    with open(path, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["patient_id", "name", "age"])
        for patient_id, p in patients.items():
            writer.writerow([patient_id, p.name, p.age])
