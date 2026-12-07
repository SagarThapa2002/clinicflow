"""Patient logic for ClinicFlow no input() or print() here, only logic."""
class PatientNotFoundError(Exception):
    """Raised when a patient ID doesnt exits. """




def parse_age(raw: str) -> int:
    """Turn user input into an age. Raie ValueError if invlaid"""

    try:
        age = int(raw.strip())

    except ValueError as e:
        raise ValueError("Age must be a number") from e

    if not 0 <= age <= 130:
        raise ValueError("Age must be 0-130")

    return age

def add_patient(patients: dict, patient_id: str, name: str, age: int) -> dict:

    """Add a patient to the dict and return it. Raise ValueError if invalid. """

    if patient_id in patients:
        raise ValueError(f"Patient Id {patient_id} already exits. ")

    if not name.strip():
        raise ValueError("Name cannot be empty")

    patients[patient_id] = {"name": name.strip(), "age": age}
    return patients

def list_patients(patients: dict) -> list[str]:
    """Return formatted strings like 'S1: John (34)' , or [] if empty. """
    return [
        f"{patient_id}: {info['name']} ({info['age']})"
        for patient_id, info in patients.items()
    ]

def find_patient(patients: dict, patient_id: str) -> dict:
    """Return the details dict for patient_id, or raies keyError if missing."""
    if patient_id not in patients:
        raise PatientNotFoundError(f"Patient {patient_id} not found")

    return patients[patient_id]
