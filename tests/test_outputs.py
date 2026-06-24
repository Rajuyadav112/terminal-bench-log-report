import json
from pathlib import Path


def test_report_exists():
    """The agent produced a report file."""
    assert Path("/app/report.json").exists(), "no report.json found"


def test_report_nonempty():
    """The report file is not empty."""
    assert Path("/app/report.json").stat().st_size > 0, "report.json is empty"


def test_report_content():
    """The report contains the correct summary stats."""
    with open("/app/report.json") as f:
        data = json.load(f)
    assert data.get("total_requests") == 6, f"Expected 6 total_requests, got {data.get('total_requests')}"
    assert data.get("unique_ips") == 3, f"Expected 3 unique_ips, got {data.get('unique_ips')}"
    assert data.get("top_path") == "/index.html", f"Expected /index.html as top_path, got {data.get('top_path')}"
