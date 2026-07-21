import json
from pathlib import Path

REPORT = Path("/app/report.json")

def test_success_criterion_1_report_exists():
    """Verifies instruction.md criterion 1: save the JSON report at /app/report.json."""
    assert REPORT.exists(), "report.json not found"

def test_success_criterion_2_total_requests_and_unique_ips():
    """Verifies instruction.md criterion 2: total_requests and unique_ips are correct."""
    data = json.loads(REPORT.read_text())
    assert data["total_requests"] == 6
    assert data["unique_ips"] == 3

def test_success_criterion_3_top_path():
    """Verifies instruction.md criterion 3: top_path is correct."""
    data = json.loads(REPORT.read_text())
    assert data["top_path"] == "/index.html"