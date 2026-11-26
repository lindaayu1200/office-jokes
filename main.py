"""Copy this competition entry's joke verbatim to the required output file."""

import os


def main():
    base_dir = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(base_dir, "line.txt"), "rb") as source:
        content = source.read()

    output_dir = "/output"
    try:
        os.makedirs(output_dir, exist_ok=True)
        output_path = os.path.join(output_dir, "entry.txt")
        with open(output_path, "wb") as destination:
            destination.write(content)
    except OSError:
        output_dir = os.path.join(base_dir, "output")
        os.makedirs(output_dir, exist_ok=True)
        output_path = os.path.join(output_dir, "entry.txt")
        with open(output_path, "wb") as destination:
            destination.write(content)


if __name__ == "__main__":
    main()
"""Copy the joke line to the requested output file."""

import os
from pathlib import Path


def main():
    """Read line.txt as bytes and write it to the output location."""
    script_dir = Path(__file__).resolve().parent
    source = script_dir / "line.txt"
    try:
        os.makedirs("/output", exist_ok=True)
        destination = Path("/output/entry.txt")
    except OSError:
        fallback = script_dir / "output"
        os.makedirs(fallback, exist_ok=True)
        destination = fallback / "entry.txt"
    destination.write_bytes(source.read_bytes())


if __name__ == "__main__":
    main()
