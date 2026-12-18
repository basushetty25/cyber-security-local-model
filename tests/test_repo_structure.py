"""Basic repository structure and hygiene checks for Day 1."""

from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent


def test_required_directories_exist() -> None:
    expected = [
        "models",
        "datasets/raw",
        "datasets/processed",
        "data_preprocessing",
        "training",
        "rag",
        "embeddings",
        "backend",
        "frontend",
        "integrations",
        "evaluation",
        "reports",
        "notebooks",
        "scripts",
        "tests",
        "docs",
    ]
    for rel in expected:
        assert (PROJECT_ROOT / rel).is_dir(), f"Missing directory: {rel}"


def test_gitignore_protects_sensitive_artifacts() -> None:
    gitignore = (PROJECT_ROOT / ".gitignore").read_text(encoding="utf-8")
    for pattern in [".env", ".venv/", "*.gguf", "datasets/raw/", "embeddings/chroma_db/"]:
        assert pattern in gitignore, f".gitignore missing pattern: {pattern}"
