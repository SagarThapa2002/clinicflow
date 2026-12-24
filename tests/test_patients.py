import pytest

from clinicflow.models import Patient
from clinicflow.patients import (
    PatientNotFoundError,
    add_patient,
    find_patient,
    list_patients,
    parse_age,
    iter_adults
)


@pytest.mark.parametrize(
    "raw, expected",
    [
        ("25", 25),
        (" 40 ", 40),  # spaces are stripped
        ("0", 0),  # lower edge
        ("130", 130),  # upper edge
    ],
)
def test_parse_age_valid(raw, expected):
    assert parse_age(raw) == expected


@pytest.mark.parametrize("raw", ["abc", "", "12.5", "twenty"])
def test_parse_age_not_a_number(raw):
    with pytest.raises(ValueError, match="Age must be a number"):
        parse_age(raw)


@pytest.mark.parametrize("raw", ["-1", "131", "200"])
def test_parse_age_out_of_range(raw):
    with pytest.raises(ValueError, match="Age must be 0-130"):
        parse_age(raw)


def test_add_patient_success():
    patients = {}
    result = add_patient(patients, "A1", "Josh", 29)
    assert result == {"A1": Patient("A1", "Josh", 29)}
    assert result is patients


def test_add_patient_duplicate_id():
    patients = {"A1": {"name": "Josh", "age": 29}}
    with pytest.raises(ValueError, match="Patient ID A1 already exists."):
        add_patient(patients, "A1", "Max", 38)


def test_add_patient_empty_name():
    with pytest.raises(ValueError, match="Name cannot be empty"):
        add_patient({}, "p3", " ", 30)


def test_add_patient_strips_name():
    patients = add_patient({}, "P3", " Matt ", 39)
    assert patients["P3"].name == "Matt"


def test_list_patients_with_entries():
    records = {
        "S1": Patient("S1", "John", 34),
        "S2": Patient("S2", "Ruhi", 24),
    }
    assert list_patients(records) == ["S1: John (34)", "S2: Ruhi (24)"]


def test_list_patients_empty():
    assert list_patients({}) == []


def test_find_patient_missing_id_raises():
    with pytest.raises(PatientNotFoundError):
        find_patient({}, "S9")


def test_find_patient_exitsting_id():
    records = {"S2": {"name": "Ruhi", "age": 24}}
    assert find_patient(records, "S2") == {"name": "Ruhi", "age": 24}


def test_iter_adults():
    patients = {
        "A1" : Patient("A1", "kid", 12),
        "A2" : Patient("A2", "Adult", 24),

    }

    adults = list(iter_adults(patients))

    assert len(adults) == 1
    assert adults[0].name == "Adult"