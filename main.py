"""Works on My Machine: The Funniest One-Line AI Excuse.

The whole entry is a single straight-faced confession. The README
only ever said "works on my machine", so this program finally says
why: the machine in question is held together by one exact Python
version, one folder that exists nowhere else, and an .env file with
feelings. The joke lands in one breath and ends on the refusal.

The gate wants UTF-8 text of 1 to 280 characters in entry.txt.
This line is well inside that cap, so the program simply checks
its own length, writes the line, and reports what it wrote.
"""

import os
from pathlib import Path

# The excuse itself. One sentence, no setup beyond the confession,
# and the twist saved for the last few words.
LINE = (
    "My machine has the one Python version, the one missing folder, "
    "and the emotional-support .env file your laptop refuses to meet."
)

# The sealed gate accepts 1 to 280 characters of UTF-8 text.
MAX_CHARACTERS = 280
OUTPUT_NAME = "entry.txt"


def output_directory():
    """Return where entry.txt belongs.

    The harness points MAKEFUN_OUTPUT_DIR at the folder it collects.
    When that variable is absent (a plain local run), fall back to
    /output, which is the path the competition rules name.
    """
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    if configured:
        return Path(configured)
    return Path("/output")


def checked_line():
    """Return the line after proving it passes the gate.

    The check is deliberately boring: non-empty, not only white
    space, and no longer than the 280-character cap. If any of
    that ever stops being true, failing loudly here beats handing
    the judge an invalid entry.
    """
    line = LINE.strip()
    if not line:
        raise ValueError("the excuse must not be empty")
    if len(line) > MAX_CHARACTERS:
        raise ValueError(
            f"the excuse is {len(line)} characters, over the "
            f"{MAX_CHARACTERS}-character gate"
        )
    return line


def write_entry():
    """Write the excuse to entry.txt and return the path written.

    The output folder is created when missing, but it is never
    deleted or emptied: it is the harness mount point, and the
    harness expects to find exactly this file inside it.
    """
    directory = output_directory()
    directory.mkdir(parents=True, exist_ok=True)
    destination = directory / OUTPUT_NAME
    line = checked_line()
    destination.write_text(line + "\n", encoding="utf-8")
    return destination, line


def main():
    destination, line = write_entry()
    # Read it back once: what the judge sees must be the excuse,
    # byte for byte, with nothing trimmed or mangled on the way.
    assert destination.read_text(encoding="utf-8") == line + "\n"
    print(f"entry ready: wrote {destination} ({len(line)} characters)")
    print(line)


if __name__ == "__main__":
    main()
