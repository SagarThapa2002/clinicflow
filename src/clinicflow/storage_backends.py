from abc import ABC, abstractmethod
from pathlib import Path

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