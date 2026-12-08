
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
        )