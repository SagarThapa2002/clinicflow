import logging
from pathlib import Path
import argparse
import os

from clinicflow.storage_backends import JsonStorage, Storage, SqliteStorage, PostgresStorage
from clinicflow.utils import timer


from clinicflow.patients import (
    PatientNotFoundError,
    add_patient,
    find_patient,
    list_patients,
    parse_age,
)

DATA_FILE = Path("patients.json")
SQLITE_FILE = Path("patients.db")
logger = logging.getLogger(__name__)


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
        logger.error("Could not load patient data: %s", exc)
        print(f"Error: {exc}")
        return

    logger.info("ClinicFlow started with %d patients", len(patients))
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
                with timer("save patients"):
                    storage.save(patients)
                logger.info("Patient %s added", patient_id)
                print(f"Added {patient_id}")

            except ValueError as e:
                logger.warning("Invalid patient input: %s", e)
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
                logger.info("Patient %s not found", patient_id)
                print(f"Error: {e}")

        elif choice == "4":
            print("Goodbye")
            break

        else:
            print("please choose 1, 2, 3 or 4")

def build_parser() -> argparse.ArgumentParser:

    parser = argparse.ArgumentParser(description="ClinicFlow patient records")
    sub = parser.add_subparsers(dest="command")

    sub.add_parser("list", help="List all patients")

    add = sub.add_parser("add", help="Add a patient")
    add.add_argument("patient_id")
    add.add_argument("name")
    add.add_argument("age", type=int)

    find = sub.add_parser("find", help="Find a patient")
    find.add_argument("patient_id")
    return parser


def run_command(args: argparse.Namespace, storage: Storage) -> None:
    try:
        patients = storage.load()
    except ValueError as exc:
        logger.error("Could not load patient data: %s", exc)
        print(f"Error: {exc}")
        return 

    if args.command == "list":
        lines = list_patients(patients)
        if not lines:
            print("No patients yet")
        else:
            for line in lines:
                print(line)

    elif args.command == "add":
        try:
            add_patient(patients, args.patient_id, args.name, args.age)
            with timer("save patients"):
                storage.save(patients)
            logger.info("Patient %s added", args.patient_id)
            print(f"Added {args.patient_id}")
        except ValueError as e:
            logger.warning("Invalid patient input: %s", e)
            print(f"Error: {e}")

    elif args.command == "find":
        try:
            p = find_patient(patients, args.patient_id)
            print(f"{p.name} ({p.age})")
        except PatientNotFoundError as e:
            logger.info("Patient %s not found", args.patient_id)
            print(f"Error: {e}")

def make_storage() -> Storage:

    backend = os.environ.get("CLINICFLOW_STORAGE", "json")
    if backend == "sqlite":
        return SqliteStorage(SQLITE_FILE)
    if backend == "postgres":
        database_url = os.getenv(
            "DATABASE_URL",
            "postgresql+psycopg://localhost/clinicflow",
        )
        return PostgresStorage(database_url)
        
    if backend == "json":
        return JsonStorage(DATA_FILE)
    raise ValueError(f"Unknown storage backend: {backend!r}")

    
if __name__ == "__main__":
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s %(levelname)s %(name)s: %(message)s",
    )
    args = build_parser().parse_args()
    storage = make_storage()
    if args.command is None:
        main(storage)
    else:
        run_command(args, storage)
