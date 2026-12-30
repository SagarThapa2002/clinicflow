import pytest
from clinicflow.main import main, build_parser, run_command, make_storage
from clinicflow.models import Patient
from clinicflow.storage_backends import InMemoryStorage, JsonStorage, SqliteStorage, PostgresStorage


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

def test_find_existing_patient(monkeypatch, capsys, memory_storage, sample_patients):
    memory_storage.save(sample_patients)
    answers = iter(["3", "S1", "4"])
    monkeypatch.setattr("builtins.input", lambda prompt="": next(answers))

    main(memory_storage)

    out = capsys.readouterr().out

    assert "John (34)" in out


def test_cli_add_then_list(memory_storage, capsys):
    parser = build_parser()

    run_command(parser.parse_args(["add", "S3", "Zoe", "43"]), memory_storage)
    run_command(parser.parse_args(["list"]), memory_storage)

    out = capsys.readouterr().out
    assert "Added S3" in out
    assert "S3: Zoe (43)" in out


def test_make_storage_picks_sqlite(monkeypatch, tmp_path):
    monkeypatch.chdir(tmp_path)
    monkeypatch.setenv("CLINICFLOW_STORAGE", "sqlite")

    assert isinstance(make_storage(), SqliteStorage)


def test_make_storage_defaults_to_json(monkeypatch):
    monkeypatch.delenv("CLINICFLOW_STORAGE", raising=False)

    assert isinstance(make_storage(), JsonStorage)

def test_make_storage_rejects_unknown(monkeypatch):
    monkeypatch.setenv("CLINICFLOW_STORAGE", "mongo")

    with pytest.raises(ValueError, match="Unknown storage backend"):
        make_storage()

def test_make_storage_picks_postgres(monkeypatch):
    test_url = "postgresql+psycopg://localhost/clinicflow_test"
    monkeypatch.setenv("CLINICFLOW_STORAGE", "postgres")
    monkeypatch.setenv("DATABASE_URL", test_url)

    storage = make_storage()
    assert isinstance(storage, PostgresStorage)
