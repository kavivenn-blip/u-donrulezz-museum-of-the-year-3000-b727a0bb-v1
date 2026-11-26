"""Museum of the Year 3000.

A program that writes one short text to /output/entry.txt: the museum
label a museum in the year 3000 places next to an ordinary object from
today — a parking meter. The label is 145 Unicode code points long.

Python 3.13, standard library only. No network, no dependencies,
no randomness, no timestamps: every run writes the same bytes.
"""

from pathlib import Path

TEXT = (
    "Parking meter, c. 2023. Humans fed it coins so their cars could "
    "legally stand still. It never once accepted an apology, and it "
    "never gave change."
)

OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    code_points = len(TEXT)
    assert 1 <= code_points <= 200, f"text is {code_points} code points"
    assert TEXT.strip(), "text must not be only white space"
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.parent.chmod(0o755)
    OUTPUT_PATH.write_text(TEXT, encoding="utf-8")
    OUTPUT_PATH.chmod(0o644)


if __name__ == "__main__":
    main()
