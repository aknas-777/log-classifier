import pytest
from fastapi.testclient import TestClient

from main import app

client = TestClient(app)


def post(line):
    return client.post("/classify", json={"line": line})


@pytest.mark.parametrize("line,mitre", [
    ("Failed password for root", "T1110"),
    ("id=1 UNION SELECT password FROM users", "T1190"),
    ("EventID=1102", "T1070.001"),
])
def test_detects(line, mitre):
    assert mitre in [x["mitre"] for x in post(line).json()]


def test_normal_log():
    assert post("Accepted password for user").json() == []


@pytest.mark.parametrize("line", ["", "a" * 10001])
def test_bad_input(line):
    assert post(line).status_code == 422


def test_health():
    assert client.get("/health").status_code == 200
