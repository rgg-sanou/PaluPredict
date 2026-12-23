import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

from palupredict.security.reference_store import save_reference
from palupredict.security.integrity import verify_file_integrity


class TestIntegrity(unittest.TestCase):

    def test_valid_file(self):
        with TemporaryDirectory() as temp_dir:
            folder = Path(temp_dir)
            source = folder / "sample.txt"
            references = folder / "references.json"

            source.write_text("Original data", encoding="utf-8")
            save_reference(str(source), references)

            self.assertTrue(
                verify_file_integrity(str(source), references)
            )

    def test_modified_file(self):
        with TemporaryDirectory() as temp_dir:
            folder = Path(temp_dir)
            source = folder / "sample.txt"
            references = folder / "references.json"

            source.write_text("Original data", encoding="utf-8")
            save_reference(str(source), references)

            source.write_text("Modified data", encoding="utf-8")

            self.assertFalse(
                verify_file_integrity(str(source), references)
            )

    def test_missing_file(self):
        with TemporaryDirectory() as temp_dir:
            source = Path(temp_dir) / "missing.txt"
            references = Path(temp_dir) / "references.json"

            with self.assertRaises(FileNotFoundError):
                verify_file_integrity(str(source), references)


if __name__ == "__main__":
    unittest.main()