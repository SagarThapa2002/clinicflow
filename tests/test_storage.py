import pytest
from clinicflow.storage import save_patients, load_patients, export_patients_csv
from clinicflow.models import Patient

def test_save_then_load_roundtrip(tmp_path):
    path = tmp_path / "patients.json"
    patients = {"S1": Patient("S1", "John", 34)}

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

def test_export_patients_csv(tmp_path):
    path = tmp_path / "patients.csv"
    patients = {"S1": Patient("S1", "John", 34),
                "S2": Patient("S2", "Mike", 24),
                }

    export_patients_csv(path, patients)
    text = path.read_text()

    assert "patient_id,name,age" in text
    assert "S1,John,34" in text
    assert "S2,Mike,24" in text

def test_load_old_format_raises(tmp_path):
    path = tmp_path / "old.json"
    path.write_text('{"S1": {"name": "John", "age": 34}}')

    with pytest.raises(ValueError, match="corrupt"):
        load_patients(path)

