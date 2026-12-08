from pathlib import Path


def load_data(file: str, dataset: str = "input") -> list[str]:
    """Load a text dataset from the supplied script's directory."""
    path = Path(file).resolve().parent / f"{dataset}.txt"
    return path.read_text(encoding="utf-8").splitlines()