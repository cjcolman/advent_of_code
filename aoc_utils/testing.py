from collections.abc import Callable
from .inputs import load_data


def test_examples(
    file: str,
    solver: Callable,
    examples: dict
) -> None:
    """Test a solver against example datasets."""
    for dataset, expected in examples.items():
        actual = solver(load_data(file, dataset))

        if actual == expected:
            print(f"PASS: {dataset}")
        else:
            print(
                f"FAIL: {dataset} | "
                f"Expected: {expected} | "
                f"Actual: {actual}"
            )