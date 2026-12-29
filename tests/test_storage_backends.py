import pytest

from clinicflow.storage_backends import InMemoryStorage, JsonStorage, Storage, SqliteStorage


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


def test_in_memory_storage_starts_empty(memory_storage):
    assert memory_storage.load() == {}

def test_sqlite_storage_roundtrip(tmp_path, sample_patients):
    storage = SqliteStorage(tmp_path / "patients.db")

    storage.save(sample_patients)
    loaded = storage.load()

    assert loaded == sample_patients

def test_sqlite_storage_starts_empty(tmp_path):
    storage = SqliteStorage(tmp_path / "patients.db")
    assert storage.load() == {}


def test_sqlite_save_replaces_old_data(tmp_path, sample_patients):
    storage = SqliteStorage(tmp_path / "patients.db")
    storage.save(sample_patients)

    storage.save({"S1": sample_patients["S1"]})

    assert set(storage.load()) == {"S1"}

