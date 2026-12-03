"""Planet Earth v2.0 Patch Notes - entry 1.

Writes the winning patch-note line to /output/entry.txt.
The output directory comes from MAKEFUN_OUTPUT_DIR (set by the grader),
defaulting to /output. Nothing is read from or written to the working
directory, which the grader mounts read-only.
"""

import os

LINE = "Deprecated: the four seasons \u2014 telemetry shows only 'too hot' and 'too cold' are in active use; support ends in v2.1."


def main():
    # Sealed scorer gate: /output/entry.txt must be 1-180 characters.
    if not 1 <= len(LINE) <= 180:
        raise ValueError("patch-note line must be 1-180 characters")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
