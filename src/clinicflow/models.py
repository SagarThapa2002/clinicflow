"""
class Patient:
    def __init__(self, patient_id: str, name: str, age: int) -> None:

        if not name.strip():
            raise ValueError("Name cannot be empty")
        if not (0<= age <=130):
            raise ValueError("Age must be 0-130")

        self.patient_id = patient_id
        self.name = name.strip()
        self.age = age


    def __repr__(self) -> str:

        return (
            f"Patient(id={self.patient_id!r}, name={self.name!r}, age={self.age})"
        )"""

from dataclasses import asdict, dataclass


@dataclass
class Patient:
    patient_id: str
    name: str
    age: int

    def __post_init__(self) -> None:
        if not self.name.strip():
            raise ValueError("Name cannot be empty.")
        if not (0 <= self.age <= 130):
            raise ValueError("Age must be 0-130.")
        self.name = self.name.strip()

    def to_dict(self) -> dict:
        return asdict(self)

    @classmethod
    def from_dict(cls, data: dict) -> "Patient":
        return cls(data["patient_id"], data["name"], data["age"])


    @property
    def is_adult(self) -> bool:
        return self.age >= 18