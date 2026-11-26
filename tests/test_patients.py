import pytest
from clinicflow.patients import add_patient, parse_age, list_patients, find_patient


@pytest.mark.parametrize("raw, expected", [
    ("25", 25),
    (" 40 ", 40),   #spaces are stripped
    ("0", 0),       #lower edge
    ("130", 130),   #upper edge
])
def test_parse_age_valid(raw, expected):
    assert parse_age(raw) == expected

@pytest.mark.parametrize("raw", ["abc","","12.5","twenty"])
def test_parse_age_not_a_number(raw):
    with pytest.raises(ValueError, match="Age must be a number"):
        parse_age(raw)

    
@pytest.mark.parametrize("raw", ["-1", "131", "200"])
def test_parse_age_out_of_range(raw):
    with pytest.raises(ValueError, match="Age must be 0-130"):
        parse_age(raw)


def test_add_patient_success():
    patients ={}
    result = add_patient(patients, "A1", "Josh", 29)
    assert result == {"A1": {"name": "Josh", "age": 29}}
    assert result is patients


def test_add_patient_duplicate_id():
    patients = {"A1": {"name": "Josh", "age": 29}}
    with pytest.raises(ValueError, match="already exits"):
        add_patient(patients, "A1", "Max", 38)

def test_add_patient_empty_name():
    with pytest.raises(ValueError, match="Name cannot be empty"):
        add_patient({}, "p3", " ", 30)


def test_add_patient_strips_name():
    patients = add_patient({}, "P3", " Matt ", 39)
    assert patients["P3"]["name"] == "Matt"


def test_list_patients_with_entries():
    records = {
        "S1" : {"name": "John", "age": 34},
        "S2" : {"name": "Ruhi", "age": 24},

    }
    assert list_patients(records) == ["S1: John (34)", "S2: Ruhi (24)"]

def test_list_patients_empty():
    assert list_patients({})== []

def test_find_patient_missing_id_raises():
    records = {"S1": {"name": "John", "age": 34}}
    with pytest.raises(KeyError, match="Patient S9 not found"):
        find_patient(records, "S9")

def test_find_patient_exitsting_id():
    records = {"S2": {"name": "Ruhi", "age": 24}}
    assert find_patient(records, "S2") == {"name": "Ruhi", "age": 24}