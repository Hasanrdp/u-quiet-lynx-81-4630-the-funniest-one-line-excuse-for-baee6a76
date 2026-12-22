"""Write one line: an excuse for wearing pajamas all day."""

import hashlib
import os

LINE = (
    "My neighbor already saw me take the trash out in these at 7 a.m., "
    "and changing now would make it look like I dressed up just for him."
)

# Pinned so a stray edit to the line fails loudly instead of shipping.
EXPECTED_BYTES = 134
EXPECTED_SHA256 = "1d3b926468a45a27bc136998173285b3ca9b6ac321a811d30110ea7da7de68b4"


def main() -> None:
    payload = (LINE + "\n").encode("utf-8")
    assert 1 <= len(LINE) <= 200 and "\n" not in LINE
    assert len(payload) == EXPECTED_BYTES, len(payload)
    assert hashlib.sha256(payload).hexdigest() == EXPECTED_SHA256
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "wb") as fh:
        fh.write(payload)


if __name__ == "__main__":
    main()
