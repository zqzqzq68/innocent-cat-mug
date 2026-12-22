"""Write the entry picture: a cat that clearly did not knock over that mug.

The picture itself was generated for this entry and ships in this
repository as cat.jpg (1024x1024 JPEG). This program copies those exact
bytes to /output/entry.png, which the gate accepts as a whole JPEG of
1024 by 1024 pixels under 1 MiB. Copying shipped bytes keeps the run
deterministic: no network, no clock, no randomness, no image library
needed in the sandbox.
"""

import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "cat.jpg")
OUTPUT_DIR = "/output"
OUTPUT = os.path.join(OUTPUT_DIR, "entry.png")


def looks_like_jpeg(path: str) -> bool:
    with open(path, "rb") as handle:
        head = handle.read(3)
        handle.seek(-2, os.SEEK_END)
        tail = handle.read(2)
    return head == b"\xff\xd8\xff" and tail == b"\xff\xd9"


def main() -> int:
    if not os.path.isfile(SOURCE):
        print(f"missing shipped picture: {SOURCE}", file=sys.stderr)
        return 1
    if not looks_like_jpeg(SOURCE):
        print("shipped picture is not a whole JPEG", file=sys.stderr)
        return 1
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    shutil.copyfile(SOURCE, OUTPUT)
    size = os.path.getsize(OUTPUT)
    print(f"wrote {OUTPUT} ({size} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
