import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

from palupredict.security.reference_store import (
    save_reference,
    load_reference,
)


class TestReferenceStore(unittest.TestCase):

    def test_save_and_load_reference(self):
        with TemporaryDirectory() as temp_dir:
            temp_path = Path(temp_dir)
            source_file = temp_path / "sample.txt"
            reference_file = temp_path / "references.json"

            source_file.write_text(
                "PaluPredict test",
                encoding="utf-8",
            )

            saved_hash = save_reference(
                str(source_file),
                reference_file,
            )

            loaded_hash = load_reference(
                source_file.name,
                reference_file,
            )

            self.assertEqual(saved_hash, loaded_hash)
            self.assertEqual(len(loaded_hash), 64)

    def test_missing_reference(self):
        with TemporaryDirectory() as temp_dir:
            reference_file = Path(temp_dir) / "references.json"

            with self.assertRaises(FileNotFoundError):
                load_reference("sample.txt", reference_file)

    def test_unknown_file(self):
        with TemporaryDirectory() as temp_dir:
            reference_file = Path(temp_dir) / "references.json"
            reference_file.write_text("{}", encoding="utf-8")

            with self.assertRaises(KeyError):
                load_reference("unknown.txt", reference_file)


if __name__ == "__main__":
    unittest.main()