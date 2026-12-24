"""Print the SHA-256 digest of a file's original bytes."""

import argparse
import hashlib
from pathlib import Path


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", type=Path)
    args = parser.parse_args()
    try:
        with args.file.open("rb") as source:
            digest = hashlib.file_digest(source, "sha256").hexdigest()
    except (OSError, ValueError) as error:
        parser.error(str(error))
    print(digest)


if __name__ == "__main__":
    main()
