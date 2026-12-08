from collections.abc import Callable
from .inputs import load_data


def test_examples(
    file: str,
    solver: Callable,
    examples: dict,
    parser: Callable | None = None
) -> None:
    """Test a solver against example datasets."""
    for dataset, expected in examples.items():
        data = load_data(file, dataset)

        if parser is not None:
            data = parser(data)

        actual = solver(data)

        if actual == expected:
            print(f"PASS: {dataset}")
        else:
            print(
                f"FAIL: {dataset} | "
                f"Expected: {expected} | "
                f"Actual: {actual}"
            )