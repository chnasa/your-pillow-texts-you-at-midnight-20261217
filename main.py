"""Your Pillow Texts You at Midnight - make.fun entry.

One funny line, at most 140 characters, ending with a period: the
midnight text a pillow sends the person sleeping on it. The pillow
opens like a fed-up coworker ("per my last fluff"), names the exact
load it is carrying (214 unresolved thoughts), and lands the twist
in the final clause, where the all-night meeting turns out to have
been a dream all along. 113 of the 140 characters; the rest is
breathing room the punchline does not need.

This module's only job is to write that line out byte-for-byte,
deterministically, on every run.
"""

import os

MAX_CHARS = 140
ENTRY_FILENAME = "entry.txt"
DEFAULT_OUTPUT_DIR = "/output"
OUTPUT_DIR_ENV = "MAKEFUN_OUTPUT_DIR"

LINE = (
    "Per my last fluff, your head has brought 214 unresolved "
    "thoughts to bed and this meeting could have been a dream."
)


def validate(line):
    """Fail fast if the line ever stops meeting the brief.

    Single line, non-empty, within budget, ends with a period.
    Checked on every run so a careless edit cannot silently ship
    an entry the gate would reject.
    """
    if not line or "\n" in line or "\r" in line:
        raise ValueError("entry must be a single non-empty line")
    if len(line) > MAX_CHARS:
        raise ValueError(
            "entry is %d chars, brief allows at most %d"
            % (len(line), MAX_CHARS)
        )
    if not line.endswith("."):
        raise ValueError("entry must end with a period")
    return line


def output_path():
    """Where the grader expects the entry.

    MAKEFUN_OUTPUT_DIR overrides the default /output so the same
    script can be verified locally in a scratch directory.
    """
    out_dir = os.environ.get(OUTPUT_DIR_ENV, DEFAULT_OUTPUT_DIR)
    return os.path.join(out_dir, ENTRY_FILENAME)


def write_entry(path, line):
    """Write the line as UTF-8 with a single trailing newline.

    newline="\\n" pins the line ending on every platform, and the
    explicit chmod keeps the file world-readable (0644) regardless
    of the umask the grader runs under. Re-running overwrites any
    stale entry.txt with identical bytes.
    """
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(line + "\n")
    os.chmod(path, 0o644)
    return path


def main():
    write_entry(output_path(), validate(LINE))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
