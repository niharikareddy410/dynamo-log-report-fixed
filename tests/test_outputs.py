import json
from pathlib import Path

REPORT = Path("/app/report.json")


def test_report_schema():
    """Criterion 1: /app/report.json is a JSON object with exactly total_requests, unique_ips, and top_path."""
    assert REPORT.exists(), "missing /app/report.json"
    data = json.loads(REPORT.read_text())
    assert isinstance(data, dict)
    assert set(data.keys()) == {"total_requests", "unique_ips", "top_path"}


def test_total_requests():
    """Criterion 2: total_requests equals the number of non-empty lines in /app/data/access.log."""
    data = json.loads(REPORT.read_text())
    assert data["total_requests"] == 6
    assert isinstance(data["total_requests"], int)


def test_unique_ips():
    """Criterion 3: unique_ips equals the number of distinct client IPs in the log."""
    data = json.loads(REPORT.read_text())
    assert data["unique_ips"] == 3
    assert isinstance(data["unique_ips"], int)


def test_top_path():
    """Criterion 4: top_path is the most frequent request path in the log."""
    data = json.loads(REPORT.read_text())
    assert data["top_path"] == "/index.html"
    assert isinstance(data["top_path"], str)
