# The Fridge Texts at 3AM — one needy little message from the appliance
# that has watched you open the door all night and take absolutely nothing.

import os
import stat

MESSAGE = (
    "3:07am. third time tonight you've opened me, stared, sighed, "
    "and taken nothing. are we okay?"
)


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(MESSAGE + "\n")
    os.chmod(entry_path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)


if __name__ == "__main__":
    main()
