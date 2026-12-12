import pytest
from fastapi.testclient import TestClient
from main import app

client = TestClient(app)
GOOD = {"algorithm": "LRU", "capacity": 2, "reference_string": list("ABAC")}

# TODO (Role A): delete this skip line after filling in the cache classes
@pytest.mark.skip(reason="waiting for Role A algorithms")
@pytest.mark.parametrize("name,evicted", [("LRU", "B"), ("FIFO", "A")])
def test_divergence(name, evicted):
    r = client.post("/api/simulate", json={**GOOD, "algorithm": name})
    assert r.status_code == 200
    assert r.json()["steps"][-1]["evicted"] == evicted

@pytest.mark.parametrize("change", [
    {"capacity": 0}, {"reference_string": []},
    {"algorithm": "MRU"}, {"reference_string": [""]},
])
def test_bad_input(change):
    assert client.post("/api/simulate", json={**GOOD, **change}).status_code == 422