"""The Dinner Table Argument Line — make.fun entry (program/v1).

One original one-liner: an unpopular food opinion sharp enough to start
an argument at any dinner table. The grader runs this program twice with
no network; both runs must write the same bytes to the output file.
The line is a fixed string, so the output is deterministic by
construction: no clock, no randomness, no I/O other than the single write.
"""

import os


LINE = (
    "Calling it a family recipe doesn't make it good \u2014 it just means "
    "nobody at this table has ever dared to tell Grandma she forgot the "
    "salt forty years ago."
)

# The competition caps entries at 180 characters, a single line.
MAX_CHARS = 180


def main() -> None:
    text = LINE.strip()
    if not 1 <= len(text) <= MAX_CHARS:
        raise SystemExit(
            "line must be 1-%d chars, got %d" % (MAX_CHARS, len(text))
        )
    if "\n" in text:
        raise SystemExit("line must be a single line")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    data = text.encode("utf-8")
    with open(path, "wb") as f:
        f.write(data)
    # Verify the artifact the judge will read is exactly the line.
    with open(path, "rb") as f:
        if f.read() != data:
            raise SystemExit("written bytes do not match the line")
    # The grader reads /output as another user: world-readable.
    os.chmod(path, 0o644)
    print(text)


if __name__ == "__main__":
    main()
