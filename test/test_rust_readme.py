"""maturin only reads a README inside rust/, so that copy must match the real one."""

from pathlib import Path


def test_rust_readme_matches_project_readme() -> None:
    root = Path(__file__).resolve().parents[1]
    original = (root / "README.md").read_text(encoding="utf-8")
    assert (root / "rust" / "README.md").read_text(encoding="utf-8") == original
