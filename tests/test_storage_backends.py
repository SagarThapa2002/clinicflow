import pytest

from clinicflow.storage_backends import InMemoryStorage, JsonStorage, Storage, SqliteStorage, PostgresStorage

TEST_DB_URL = "postgresql+psycopg://localhost/clinicflow_test"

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

@pytest.fixture
def pg_storage():
    storage = PostgresStorage(TEST_DB_URL)
    storage.save({})
    return storage

def test_postgres_starts_empty(pg_storage):
    result = pg_storage.load()
    assert result == {}

def test_postgres_roundtrip(pg_storage, sample_patients):
    pg_storage.save(sample_patients)
    assert pg_storage.load() == sample_patients

def test_postgres_save_replaces_old_data(pg_storage, sample_patients):
    pg_storage.save(sample_patients)
    pg_storage.save({"S1": sample_patients["S1"]})
    result = pg_storage.load()
    assert "S1" in result
    assert "S2" not in result