import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

from palupredict.security.hash_utils import calculate_sha256, verify_sha256


class TestHashUtils(unittest.TestCase):

    def test_calculate_sha256(self):
        with TemporaryDirectory() as temp_dir:
            file_path = Path(temp_dir) / "sample.txt"
            file_path.write_text("PaluPredict test", encoding="utf-8")

            result = calculate_sha256(str(file_path))

            self.assertEqual(len(result), 64)

    def test_verify_sha256_success(self):
        with TemporaryDirectory() as temp_dir:
            file_path = Path(temp_dir) / "sample.txt"
            file_path.write_text("PaluPredict test", encoding="utf-8")

            expected_hash = calculate_sha256(str(file_path))

            self.assertTrue(
                verify_sha256(str(file_path), expected_hash)
            )

    def test_verify_sha256_failure(self):
        with TemporaryDirectory() as temp_dir:
            file_path = Path(temp_dir) / "sample.txt"
            file_path.write_text("PaluPredict test", encoding="utf-8")

            self.assertFalse(
                verify_sha256(str(file_path), "incorrect_hash")
            )


if __name__ == "__main__":
    unittest.main()