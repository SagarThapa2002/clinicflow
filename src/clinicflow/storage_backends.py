import sqlite3
from sqlalchemy import create_engine, text
from abc import ABC, abstractmethod
from pathlib import Path

from clinicflow.models import Patient
from clinicflow.storage import load_patients, save_patients


class Storage(ABC):
    @abstractmethod
    def load(self) -> dict: ...

    @abstractmethod
    def save(self, patients: dict) -> None: ...


class JsonStorage(Storage):
    def __init__(self, path: Path) -> None:
        """Store patients in a JSON file."""
        self.path = path

    def load(self) -> dict:
        return load_patients(self.path)

    def save(self, patients: dict) -> None:
        save_patients(self.path, patients)


class InMemoryStorage(Storage):
    def __init__(self) -> None:
        self._patients: dict = {}

    def load(self) -> dict:
        return dict(self._patients)

    def save(self, patients: dict) -> None:
        self._patients = dict(patients)

class SqliteStorage(Storage):

    def __init__(self, path: Path) -> None:
        self.path = path
        conn = sqlite3.connect(self.path)
        try:
            conn.execute("""
                CREATE TABLE IF NOT EXISTS patients (
                    patient_id TEXT PRIMARY KEY,
                    name       TEXT NOT NULL,
                    age        INTEGER NOT NULL CHECK (age BETWEEN 0 AND 130)
                )
            """)
            conn.commit()
        finally:
            conn.close()

    def load(self) -> dict:
        conn = sqlite3.connect(self.path)
        try:
            rows = conn.execute(
                "SELECT patient_id, name, age FROM patients"
            ).fetchall()
        finally:
            conn.close()
        return {pid: Patient(pid, name, age) for pid, name, age in rows}

    def save(self, patients: dict) -> None:
        conn = sqlite3.connect(self.path)
        try:
            conn.execute("DELETE FROM patients")
            for p in patients.values():
                conn.execute(
                    "INSERT INTO patients VALUES (?, ?, ?)",
                    (p.patient_id, p.name, p.age),
                )
            conn.commit()
        finally:
            conn.close()

class PostgresStorage(Storage):
    """Store patients in a PostgreSQL database."""

    def __init__(self, url: str) -> None:
        self.engine = create_engine(url)
        with self.engine.begin() as conn:
            conn.execute(text("""
                CREATE TABLE IF NOT EXISTS patients (
                    patient_id TEXT PRIMARY KEY,
                    name TEXT NOT NULL,
                    age INTEGER NOT NULL CHECK (age BETWEEN 0 AND 130)
                )
            """))

    def load(self) -> dict:
        with self.engine.connect() as conn:
            rows = conn.execute(
                text("SELECT patient_id, name, age FROM patients")
            ).fetchall()
        return {pid: Patient(pid, name, age) for pid, name, age in rows}

    def save(self, patients: dict) -> None:
        with self.engine.begin() as conn:
            conn.execute(text("DELETE FROM patients"))
            for p in patients.values():
                conn.execute(
                    text("INSERT INTO patients VALUES (:pid, :name, :age)"),
                    {"pid": p.patient_id, "name": p.name, "age": p.age},
                )