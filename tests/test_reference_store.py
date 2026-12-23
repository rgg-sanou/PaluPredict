import unittest
from tempfile import TemporaryDirectory
from pathlib import Path

from palupredict.security.reference_store import (
    save_reference,
    load_reference,
)
from palupredict.security.hash_utils import calculate_sha256


class TestReferenceStore(unittest.TestCase):

    def test_save_reference_creates_reference(self):
        with TemporaryDirectory() as temp_dir:
            folder = Path(temp_dir)
            source = folder / "sample.txt"
            reference_file = folder / "references.json"

            source.write_text("Original data", encoding="utf-8")

            saved_hash = save_reference(str(source), reference_file)

            self.assertEqual(
                saved_hash,
                calculate_sha256(str(source)),
            )

            self.assertTrue(reference_file.exists())

    def test_load_reference_returns_saved_hash(self):
        with TemporaryDirectory() as temp_dir:
            folder = Path(temp_dir)
            source = folder / "sample.txt"
            reference_file = folder / "references.json"

            source.write_text("Original data", encoding="utf-8")

            saved_hash = save_reference(str(source), reference_file)
            loaded_hash = load_reference(source.name, reference_file)

            self.assertEqual(saved_hash, loaded_hash)

    def test_load_reference_raises_for_unknown_filename(self):
        with TemporaryDirectory() as temp_dir:
            folder = Path(temp_dir)
            source = folder / "sample.txt"
            reference_file = folder / "references.json"

            source.write_text("Original data", encoding="utf-8")
            save_reference(str(source), reference_file)

            with self.assertRaises(KeyError):
                load_reference("unknown.txt", reference_file)

    def test_existing_reference_cannot_be_overwritten(self):
        with TemporaryDirectory() as temp_dir:
            folder = Path(temp_dir)
            source = folder / "sample.txt"
            reference_file = folder / "references.json"

            source.write_text("Original data", encoding="utf-8")
            save_reference(str(source), reference_file)

            source.write_text("Modified data", encoding="utf-8")

            with self.assertRaises(FileExistsError):
                save_reference(str(source), reference_file)

            stored_hash = load_reference(
                source.name,
                reference_file,
            )

            self.assertNotEqual(
                stored_hash,
                calculate_sha256(str(source)),
            )


if __name__ == "__main__":
    unittest.main()