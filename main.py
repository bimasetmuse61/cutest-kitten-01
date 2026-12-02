#!/usr/bin/env python3
"""Cutest Kitten Picture Showdown — entry program.

Writes one AI-generated kitten picture to /output/entry.png.

The picture is shipped in this repository as kitten.jpg: a tiny ginger
kitten with huge amber eyes, one paw resting on the rim of a knitted
basket, a small yellow butterfly on its nose, in warm golden light.
This program copies that picture byte-for-byte to the output path, so
the entry is deterministic and reproducible.
"""

import hashlib
import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "kitten.jpg")
OUTPUT = "/output/entry.png"

# SHA-256 of kitten.jpg as shipped; the copy is verified against it.
EXPECTED_SHA256 = (
    "68b92bf40f09c3438e75738d3ad6f5a6b34816ff0e23ebda19539c76b9615a22"
)


def sha256_of(path):
    digest = hashlib.sha256()
    with open(path, "rb") as handle:
        for chunk in iter(lambda: handle.read(65536), b""):
            digest.update(chunk)
    return digest.hexdigest()


def main():
    if not os.path.isfile(SOURCE):
        print("error: kitten.jpg not found next to main.py", file=sys.stderr)
        return 1

    source_hash = sha256_of(SOURCE)
    if source_hash != EXPECTED_SHA256:
        print(
            "error: kitten.jpg sha256 mismatch: %s" % source_hash,
            file=sys.stderr,
        )
        return 1

    os.makedirs(os.path.dirname(OUTPUT), exist_ok=True)
    # Write atomically: a partial output must never appear at OUTPUT.
    tmp_path = OUTPUT + ".tmp"
    shutil.copyfile(SOURCE, tmp_path)

    if sha256_of(tmp_path) != EXPECTED_SHA256:
        os.remove(tmp_path)
        print("error: output did not match kitten.jpg", file=sys.stderr)
        return 1

    os.replace(tmp_path, OUTPUT)

    if sha256_of(OUTPUT) != EXPECTED_SHA256:
        print("error: output did not match kitten.jpg", file=sys.stderr)
        return 1

    size = os.path.getsize(OUTPUT)
    print("wrote %s (%d bytes)" % (OUTPUT, size))
    return 0


if __name__ == "__main__":
    sys.exit(main())
