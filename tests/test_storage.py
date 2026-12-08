import pytest
from clinicflow.storage import save_patients, load_patients

def test_save_then_load_roundtrip(tmp_path):
    path = tmp_path / "patients.json"
    patients = {"S1": {"name": "Jhon", "age": 34}}

    save_patients(path, patients)
    loaded = load_patients(path)

    assert loaded == patients

def test_load_missing_file_returns_empty(tmp_path):
    missing_path = tmp_path / "does_not_exist.json"
    result = load_patients(missing_path)
    assert result == {}

def test_load_corrupt_file_raises(tmp_path):
    path = tmp_path / "bad.json"
    path.write_text("{not json}")

    with pytest.raises(ValueError, match="corrupt"):
        load_patients(path)