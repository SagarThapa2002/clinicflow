import pytest

from clinicflow.models import Patient


def test_create_valid_patient():
    p = Patient("S1", "John", 34)

    assert p.patient_id == "S1"
    assert p.name == "John"
    assert p.age == 34


def test_name_is_stripped():
    p = Patient("S1", "  John  ", 34)

    assert p.name == "John"


@pytest.mark.parametrize("age", [0, 130])
def test_boundary_ages_are_valid(age):
    p = Patient("S1", "John", age)

    assert p.age == age


@pytest.mark.parametrize("name", ["", "   "])
def test_empty_name_raises(name):
    with pytest.raises(ValueError, match="Name cannot be empty"):
        Patient("S1", name, 34)


@pytest.mark.parametrize("bad_age", [-1, 131])
def test_age_out_of_range_raises(bad_age):
    with pytest.raises(ValueError, match="Age must be 0-130"):
        Patient("S1", "John", bad_age)


def test_repr_is_readable():
    p = Patient("S1", "John", 34)
    assert repr(p) == "Patient(patient_id='S1', name='John', age=34)"


def test_to_dict():
    p = Patient("S1", "John", 34)

    result = p.to_dict()
    assert result == {"patient_id": "S1", "name": "John", "age": 34}


def test_from_dict():
    data = {"patient_id": "S1", "name": "John", "age": 34}
    p = Patient.from_dict(data)
    assert p == Patient("S1", "John", 34)


def test_dict_roundtrip():
    original = Patient("S1", "John", 34)
    data = original.to_dict()
    rebuilt = Patient.from_dict(data)

    assert rebuilt == original

@pytest.mark.parametrize("age, expected", [(17, False), (18, True), (60, True)])
def test_is_adult(age, expected):
    p = Patient("S1", "John", age)

    assert p.is_adult == expected