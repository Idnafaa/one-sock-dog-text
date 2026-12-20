"""A text from a dog who has had a long day guarding the house.

Three concrete dog concerns in one breath: the sock eaten on duty,
the mailman formally notified of his crimes, and a couch that misses
its human. Written the way a dog would text -- lowercase, urgent,
and faintly accusatory -- well inside the 160-character cap.
"""

import os

CAP = 160

MESSAGE = (
    "u left at 9. since then i guarded the house, ate one (1) sock, "
    "and informed the mailman of his crimes. the couch misses ur "
    "butt. come home."
)


def checked_message():
    line = MESSAGE.strip()
    if "\n" in line:
        raise ValueError("a dog text is one line")
    if not 1 <= len(line) <= CAP:
        raise ValueError(f"{len(line)} characters breaks the {CAP} cap")
    return line


def entry_path():
    for name in ("MAKEFUN_OUTPUT_DIR", "OUTPUT_DIR"):
        folder = os.environ.get(name)
        if folder:
            return os.path.join(folder, "entry.txt")
    return "/output/entry.txt"


def main():
    target = entry_path()
    folder = os.path.dirname(target)
    if folder:
        os.makedirs(folder, exist_ok=True)
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(checked_message() + "\n")


if __name__ == "__main__":
    main()
