"""Your Mom's Most Repeated Line entry.

Writes one line to /output/entry.txt: the sentence mom repeats
every time rain hits the laundry line.
"""

import os

LINE = (
    "Hujan! Angkat jemuran dulu, HP belakangan — kemeja biru bapakmu "
    "jangan basah lagi, cuma itu yang masih muat, yang lain sudah jadi lap."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200, len(LINE)
    out_dir = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
