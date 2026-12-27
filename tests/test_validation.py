
import unittest

from palupredict.validation.tabular import validate_records


class TestTabularValidation(unittest.TestCase):

    def test_valid_records(self):
        records = [
            {"year": 2020, "cases": 100},
            {"year": 2021, "cases": 120},
        ]

        report = validate_records(
            records,
            required_columns={"year", "cases"},
            unique_key="year",
            numeric_columns={"year", "cases"},
            minimum_values={"cases": 0},
        )

        self.assertTrue(report.is_valid)
        self.assertEqual(report.rows_checked, 2)

    def test_empty_dataset(self):
        report = validate_records(
            [],
            required_columns={"year", "cases"},
        )

        self.assertFalse(report.is_valid)

    def test_missing_required_column(self):
        records = [{"year": 2020}]

        report = validate_records(
            records,
            required_columns={"year", "cases"},
        )

        self.assertFalse(report.is_valid)

    def test_missing_value(self):
        records = [{"year": 2020, "cases": None}]

        report = validate_records(
            records,
            required_columns={"year", "cases"},
        )

        self.assertFalse(report.is_valid)

    def test_duplicate_key(self):
        records = [
            {"year": 2020, "cases": 100},
            {"year": 2020, "cases": 120},
        ]

        report = validate_records(
            records,
            required_columns={"year", "cases"},
            unique_key="year",
        )

        self.assertFalse(report.is_valid)

    def test_non_numeric_value(self):
        records = [{"year": 2020, "cases": "unknown"}]

        report = validate_records(
            records,
            required_columns={"year", "cases"},
            numeric_columns={"cases"},
        )

        self.assertFalse(report.is_valid)

    def test_value_below_minimum(self):
        records = [{"year": 2020, "cases": -10}]

        report = validate_records(
            records,
            required_columns={"year", "cases"},
            numeric_columns={"cases"},
            minimum_values={"cases": 0},
        )

        self.assertFalse(report.is_valid)

    def test_allowed_missing_value(self):
        records = [{"year": 2020, "cases": None}]

        report = validate_records(
            records,
            required_columns={"year", "cases"},
            allow_missing={"cases"},
        )

        self.assertTrue(report.is_valid)


if __name__ == "__main__":
    unittest.main()
