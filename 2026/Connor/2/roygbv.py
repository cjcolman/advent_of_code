# %%
from pathlib import Path

# %%
def make(dataset: str = "input") -> None:
    if dataset not in ["input", "example"]:
        raise ValueError("dataset must be 'input' or 'example'")

    file = Path(__file__).parent / f"{dataset}.txt"
    with open(file, "r", encoding="utf-8") as f:
        data = f.read().splitlines()