from clinicflow.main import main
from clinicflow.storage import load_patients

def test_main_runs_and_quits(monkeypatch, capsys, tmp_path):
    monkeypatch.setattr("builtins.input", lambda prompt="": "4")
    main(tmp_path / "patients.json")
    out = capsys.readouterr().out
    assert "ClinicFlow" in out
    assert "Goodbye" in out

def test_added_patient_is_saved(monkeypatch, tmp_path):
    data_file = tmp_path / "patients.json"
    answers = iter(["1", "S1", "John", "34", "4"])
    monkeypatch.setattr("builtins.input", lambda prompt="": next(answers))

    main(data_file)

    loaded = load_patients(data_file)
    assert "S1" in loaded
    assert loaded["S1"]["name"] == "John"
    assert loaded["S1"]["age"] == 34

def test_find_missing_patient_does_not_crash(monkeypatch, capsys, tmp_path):
    answers = iter(["3", "S99", "4"])
    monkeypatch.setattr("builtins.input", lambda prompt="": next(answers))
    main(tmp_path / "patients.json")
    out = capsys.readouterr().out
    assert "not found" in out
    assert "Goodbye" in out