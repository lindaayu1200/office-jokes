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
