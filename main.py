# The Fridge Texts at 3AM — one needy little message from the appliance
# that has watched you open the door all night and take absolutely nothing.

import os
import stat
import tempfile

MESSAGE = (
    "3:07am. third time tonight you've opened me, stared, sighed, "
    "and taken nothing. are we okay?"
)


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    # Write atomically via a temp file in the same directory, then replace,
    # so a grader never sees a partially written entry.txt. The temp file
    # starts out mode 0600, so chmod the replaced file back to 0644.
    fd, tmp_path = tempfile.mkstemp(dir=output_dir, prefix=".entry-", suffix=".tmp")
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="\n") as handle:
            handle.write(MESSAGE + "\n")
            handle.flush()
            os.fsync(handle.fileno())
        os.replace(tmp_path, entry_path)
    except BaseException:
        try:
            os.unlink(tmp_path)
        except OSError:
            pass
        raise
    os.chmod(entry_path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)


if __name__ == "__main__":
    main()
