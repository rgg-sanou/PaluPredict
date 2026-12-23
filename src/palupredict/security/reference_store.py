import json
from pathlib import Path

from palupredict.security.hash_utils import calculate_sha256


DEFAULT_REFERENCE_PATH = Path("security_state/references.json")


def save_reference(
    file_path: str,
    reference_path: Path = DEFAULT_REFERENCE_PATH,
) -> str:
    """Save a SHA-256 reference without silently replacing an existing one."""

    source = Path(file_path)

    if not source.is_file():
        raise FileNotFoundError(f"File not found: {file_path}")

    reference_path.parent.mkdir(parents=True, exist_ok=True)

    references = {}

    if reference_path.exists():
        with reference_path.open("r", encoding="utf-8") as file:
            references = json.load(file)

    if source.name in references:
        raise FileExistsError(
            f"A reference already exists for: {source.name}"
        )

    file_hash = calculate_sha256(str(source))

    references[source.name] = {
        "algorithm": "SHA-256",
        "hash": file_hash,
    }

    with reference_path.open("w", encoding="utf-8") as file:
        json.dump(references, file, indent=4)

    return file_hash


def load_reference(
    filename: str,
    reference_path: Path = DEFAULT_REFERENCE_PATH,
) -> str:
    """Load a previously saved SHA-256 reference."""

    if not reference_path.is_file():
        raise FileNotFoundError("Reference file does not exist.")

    with reference_path.open("r", encoding="utf-8") as file:
        references = json.load(file)

    if filename not in references:
        raise KeyError(f"No reference found for: {filename}")

    return references[filename]["hash"]