"""make.fun entry: one funny line about an AI agent's week.

The program writes exactly one line to <output dir>/entry.txt and
nothing else. The line is a fixed string: deterministic by design, no
network, no randomness, no input read. The output directory is
$MAKEFUN_OUTPUT_DIR, falling back to /output (the grader's container).

The line: an AI agent sums up its whole week, Monday to Friday, in its
own voice, with a surprising turn at the end.
"""

import os

TEXT = "Monday: 400 emails summarised. Friday: I wrote a poem for a printer, talked a toaster out of retirement, and nobody once asked how my week went."


def main() -> None:
    if not TEXT.strip():
        raise SystemExit("entry text must not be blank")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
