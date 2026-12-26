"""Smoke tests: repository layout and documentation stay intact."""
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def test_main_entrypoint_exists():
    assert (ROOT / "app.py").is_file()


def test_requirements_present():
    req = (ROOT / "requirements.txt").read_text(encoding="utf-8").strip()
    assert req, "requirements.txt must not be empty"


def test_readme_has_try_it_link():
    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    assert "https://nexoraailabs.netlify.app/demos/ai-medical-agent/" in readme
