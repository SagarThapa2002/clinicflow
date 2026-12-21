import pytest

from clinicflow.models import Patient
from clinicflow.storage_backends import Storage, JsonStorage, InMemoryStorage


def test_cannot_create_abstract_storage():
    with pytest.raises(TypeError):
        Storage()


def test_json_storage_roundtrip(tmp_path, sample_patients):
    storage = JsonStorage(tmp_path / "patients.json")
    storage.save(sample_patients)
    loaded = storage.load()

    assert loaded == sample_patients


def test_in_memory_storage_roundtrip(memory_storage, sample_patients):
    memory_storage.save(sample_patients)
    loaded = memory_storage.load()
    assert loaded == sample_patients


def test_in_memory_storage_starts_empty():
    storage = InMemoryStorage()
    assert storage.load() == {}
