"""Patient logic for ClinicFlow no input() or print() here, only logic."""

from clinicflow.models import Patient
from collections.abc import Iterator
from clinicflow.utils import log_calls

class PatientNotFoundError(Exception):
    """Raised when a patient ID doesnt exits."""


def parse_age(raw: str) -> int:
    """Turn user input into an age. Raie ValueError if invlaid"""

    try:
        age = int(raw.strip())

    except ValueError as e:
        raise ValueError("Age must be a number") from e

    if not 0 <= age <= 130:
        raise ValueError("Age must be 0-130")

    return age

@log_calls
def add_patient(patients: dict[str, Patient], patient_id: str, name: str, age: int) -> dict[str, Patient]:
    if patient_id in patients:
        raise ValueError(f"Patient ID {patient_id} already exists.")
    patients[patient_id] = Patient(patient_id, name, age)
    return patients


def list_patients(patients: dict[str, Patient]) -> list[str]:
    return [f"{pid}: {p.name} ({p.age})" for pid, p in patients.items()]


def find_patient(patients: dict[str, Patient], patient_id: str) -> Patient:
    """Return the details dict for patient_id, or raies keyError if missing."""
    if patient_id not in patients:
        raise PatientNotFoundError(f"Patient {patient_id} not found")

    return patients[patient_id]

def iter_adults(patients: dict[str, Patient]) -> Iterator[Patient]:
    """yeild adult patients one at a time. """
    for p in patients.values():
        if p.is_adult:
            yield p
