from clinicflow.main import main
from clinicflow.models import Patient
from clinicflow.storage_backends import InMemoryStorage


def test_main_runs_and_quits(monkeypatch, capsys, tmp_path):
    monkeypatch.setattr("builtins.input", lambda prompt="": "4")
    main(InMemoryStorage())
    out = capsys.readouterr().out
    assert "ClinicFlow" in out
    assert "Goodbye" in out


def test_added_patient_is_saved(monkeypatch, tmp_path):
    storage = InMemoryStorage()
    answers = iter(["1", "S1", "John", "34", "4"])
    monkeypatch.setattr("builtins.input", lambda prompt="": next(answers))

    main(storage)

    loaded = storage.load()
    assert "S1" in loaded
    assert loaded["S1"].name == "John"
    assert loaded["S1"].age == 34


def test_find_missing_patient_does_not_crash(monkeypatch, capsys, tmp_path):
    answers = iter(["3", "S99", "4"])
    monkeypatch.setattr("builtins.input", lambda prompt="": next(answers))
    main(InMemoryStorage())
    out = capsys.readouterr().out
    assert "not found" in out
    assert "Goodbye" in out


def test_find_existing_patient(monkeypatch, capsys):
    storage = InMemoryStorage()
    storage.save({"S1": Patient("S1", "John", 34)})
    answers = iter(["3", "S1", "4"])
    monkeypatch.setattr("builtins.input", lambda prompt="": next(answers))

    main(storage)

    out = capsys.readouterr().out

    assert "John (34)" in out
