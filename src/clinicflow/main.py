from pathlib import Path
from clinicflow.storage_backends import Storage, JsonStorage
DATA_FILE = Path("patients.json")

from clinicflow.patients import (
    PatientNotFoundError,
    add_patient,
    find_patient,
    list_patients,
    parse_age,
)


MENU = """
1) ADD patient
2) List patient
3) Find patient
4) Quit
"""

def main(storage: Storage) -> None:
    try:
        patients = storage.load()
    except ValueError as exc:
        print (f"Error: {exc}")
        return
                                  
    print("ClinicFlow is running")

    while True:
        print(MENU)
        choice = input("Choose 1-4: ").strip()

        if choice == "1":
            patient_id = input("Patient ID: ").strip()
            name = input("Full Name: ").strip()
            raw_age = input("Age: ").strip()
            try:
                age = parse_age(raw_age)
                add_patient(patients, patient_id, name, age)
                storage.save(patients)
                print(f"Added {patient_id}")
            except ValueError as e:
                print(f"Error: {e}")

        elif choice == "2":
            lines = list_patients(patients)
            if not lines:
                print("No patients yet")
            else:
                for line in lines:
                    print(line)

        elif choice == "3":
            patient_id = input("Patient ID: ").strip()
            try:
                p = find_patient(patients, patient_id)
                print(f"{p.name} ({p.age})")
            except PatientNotFoundError as e:
                print(f"Error: {e}")

        elif choice == "4":
            print("Goodbye")
            break

        else:
            print("please choose 1, 2, 3 or 4")



if __name__ == "__main__":
    main(JsonStorage(DATA_FILE))