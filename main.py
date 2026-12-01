"""Standup Alibi Sprint -- one-line excuse writer.

Writes a single funny excuse for missing the morning standup to
/output/entry.txt (or wherever the grader points at).
"""

import os
import sys


ENTRY_TEXT = (
    "My smart speaker heard me say 'snooze the standup' and "
    "helpfully cancelled the meeting for the whole team."
)


def resolve_output_path() -> str:
    """Pick where entry.txt goes.

    ENTRY_OUT (a file path or a directory) wins, then
    MAKEFUN_OUTPUT_DIR, then /output/entry.txt, then a last-resort
    entry.txt in the current working directory.
    """
    entry_out = os.environ.get("ENTRY_OUT", "").strip()
    if entry_out:
        if entry_out.endswith(os.sep) or os.path.isdir(entry_out):
            return os.path.join(entry_out, "entry.txt")
        return entry_out

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    if output_dir:
        return os.path.join(output_dir, "entry.txt")

    return os.path.join("/output", "entry.txt")


def write_entry(path: str) -> str:
    """Write ENTRY_TEXT to path, creating parent dirs as needed."""
    parent = os.path.dirname(os.path.abspath(path))
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY_TEXT)
    return path


def validate(text: str) -> None:
    """Gate check, mirroring the sealed scorer: 1-180 chars, UTF-8,
    not only whitespace."""
    if not text or text.isspace():
        raise ValueError("entry text must not be empty or only whitespace")
    if len(text) > 180:
        raise ValueError(
            f"entry text is {len(text)} chars, over the 180 cap"
        )
    text.encode("utf-8")


def main() -> int:
    validate(ENTRY_TEXT)
    try:
        path = write_entry(resolve_output_path())
    except OSError:
        # /output (or the requested dir) not writable: last resort is
        # entry.txt in the current working directory.
        path = write_entry(os.path.join(os.getcwd(), "entry.txt"))
    print(f"wrote {len(ENTRY_TEXT)} chars to {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
