
from dataclasses import dataclass, field
from typing import Any, Iterable, Mapping


@dataclass
class ValidationReport:
    """Store the results of a tabular data validation."""

    errors: list[str] = field(default_factory=list)
    warnings: list[str] = field(default_factory=list)
    rows_checked: int = 0

    @property
    def is_valid(self) -> bool:
        return len(self.errors) == 0


def validate_records(
    records: Iterable[Mapping[str, Any]],
    required_columns: set[str],
    unique_key: str | None = None,
    numeric_columns: set[str] | None = None,
    allow_missing: set[str] | None = None,
    minimum_values: Mapping[str, float] | None = None,
    maximum_values: Mapping[str, float] | None = None,
) -> ValidationReport:
    """Validate the structure and basic quality of tabular records."""

    report = ValidationReport()
    rows = list(records)

    report.rows_checked = len(rows)

    if not rows:
        report.errors.append("Dataset is empty.")
        return report

    numeric_columns = numeric_columns or set()
    allow_missing = allow_missing or set()
    minimum_values = minimum_values or {}
    maximum_values = maximum_values or {}

    available_columns = set(rows[0].keys())

    missing_columns = required_columns - available_columns

    if missing_columns:
        report.errors.append(
            f"Missing required columns: {sorted(missing_columns)}"
        )
        return report

    if unique_key and unique_key not in available_columns:
        report.errors.append(
            f"Unique key column does not exist: {unique_key}"
        )
        return report

    seen_keys = set()

    for index, row in enumerate(rows, start=1):

        for column in required_columns:
            value = row.get(column)

            if column not in allow_missing and (
                value is None or str(value).strip() == ""
            ):
                report.errors.append(
                    f"Row {index}: missing value in '{column}'."
                )

        if unique_key:
            key_value = row.get(unique_key)

            if key_value is not None:
                if key_value in seen_keys:
                    report.errors.append(
                        f"Row {index}: duplicate value in '{unique_key}': "
                        f"{key_value}"
                    )
                else:
                    seen_keys.add(key_value)

        for column in numeric_columns:
            value = row.get(column)

            if value is None or str(value).strip() == "":
                continue

            try:
                number = float(value)
            except (TypeError, ValueError):
                report.errors.append(
                    f"Row {index}: '{column}' must be numeric."
                )
                continue

            if number != number or number in (float("inf"), float("-inf")):
                report.errors.append(
                    f"Row {index}: '{column}' must be finite."
                )
                continue

            if column in minimum_values and number < minimum_values[column]:
                report.errors.append(
                    f"Row {index}: '{column}' is below its minimum."
                )

            if column in maximum_values and number > maximum_values[column]:
                report.errors.append(
                    f"Row {index}: '{column}' is above its maximum."
                )

    return report
