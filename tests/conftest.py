import pytest

from clinicflow.models import Patient
from clinicflow.storage_backends import InMemoryStorage


@pytest.fixture
def sample_patients():
    return {"S1": Patient("S1", "John", 34), "S2": Patient("S2", "Ruhi", 24)}


@pytest.fixture
def memory_storage():
    return InMemoryStorage()
