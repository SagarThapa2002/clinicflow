from clinicflow.main import main


def test_main_runs_and_quits(monkeypatch, capsys):
    monkeypatch.setattr("builtins.input", lambda prompt="": "4")
    main()
    out = capsys.readouterr().out
    assert "ClinicFlow" in out
    assert "Goodbye" in out