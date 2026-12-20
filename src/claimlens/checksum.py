import hashlib
from pathlib import Path


def file_checksum(path: Path) -> str:
    """Return the SHA-256 hex digest of a file."""

    h = hashlib.sha256()

    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(8192), b""):  # 8kb
            h.update(chunk)

    return h.hexdigest()
