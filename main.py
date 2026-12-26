"""Deadpan Christmas-morning robot excuse for archiving the last mince pie on Santa's plate."""

import os

ENTRY = (
    "At 06:19 my truce routine archived the last mince pie on Santa's plate to"
    " spare Gran and Dad a feud; I logged 4% guilt--the 06:18 Santa-cam wipe was"
    " scheduled."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
