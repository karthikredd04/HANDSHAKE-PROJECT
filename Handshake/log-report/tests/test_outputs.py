import json
from pathlib import Path


def test_report_exists():
    """1. A JSON file exists at /app/report.json."""
    p = Path("/app/report.json")
    assert p.exists(), "report.json not found at /app/report.json"


def test_total_requests():
    """2. `total_requests` equals the number of non-empty request lines in /app/access.log."""
    p = Path("/app/report.json")
    data = json.loads(p.read_text())
    assert isinstance(data.get("total_requests"), int), "total_requests missing or not int"
    assert data.get("total_requests") == 10, "total_requests mismatch"


def test_unique_ips():
    """3. `unique_ips` equals the number of distinct client IP addresses in the log."""
    p = Path("/app/report.json")
    data = json.loads(p.read_text())
    assert isinstance(data.get("unique_ips"), int), "unique_ips missing or not int"
    assert data.get("unique_ips") == 5, "unique_ips mismatch"


def test_top_path():
    """4. `top_path` is the path string that appears most often in requests."""
    p = Path("/app/report.json")
    data = json.loads(p.read_text())
    assert isinstance(data.get("top_path"), str), "top_path missing or not string"
    assert data.get("top_path") == "/index.html", "top_path mismatch"
