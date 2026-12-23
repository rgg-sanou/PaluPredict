from pathlib import Path

from palupredict.security.hash_utils import verify_sha256
from palupredict.security.reference_store import (
    load_reference,
)


def verify_file_integrity(
    file_path: str,
    reference_path: Path | None = None,
) -> bool:
    """Verify a file against its stored SHA-256 reference."""

    source = Path(file_path)

    if not source.is_file():
        raise FileNotFoundError(f"File not found: {file_path}")

    if reference_path is None:
        expected_hash = load_reference(source.name)
    else:
        expected_hash = load_reference(
            source.name,
            reference_path,
        )

    return verify_sha256(
        str(source),
        expected_hash,
    )