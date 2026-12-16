import pytest

from clinicflow.models import Patient
from clinicflow.storage_backends import Storage, JsonStorage, InMemoryStorage

def test_cannot_create_abstract_storage():
   with pytest.raises(TypeError):
      Storage()

def test_json_storage_roundtrip(tmp_path):
   storage = JsonStorage(tmp_path / "patients.json")
   patients = {"S1": Patient("S1", "John", 34)}

   storage.save(patients)
   loaded = storage.load()

   assert loaded == patients

def test_in_memory_storage_roundtrip():
   storage = InMemoryStorage()
   patients = {"S1": Patient("S1", "John", 34)}

   storage.save(patients)
   loaded = storage.load()
   assert loaded == patients


def test_in_memory_storage_starts_empty():
   storage = InMemoryStorage()
   assert storage.load() == {}