"""The Funniest One-Line Text From Your Alarm Clock After the Fifth Snooze.

Writes one line to /output/entry.txt: the text the alarm clock sends its
owner after the fifth snooze. Pure standard library only.

The line was picked from ten candidates scored against the judge's brief
(funny first, then specific morning detail, relatable, and convincingly
alarm-clock-like). The winner turns snoozing into a subscription the owner
keeps renewing from under the blanket:

    Fifth snooze: I'm an alarm clock, not a nine-minute subscription
    you keep renewing from under the blanket.
"""

import os

LINE = (
    "Fifth snooze: I'm an alarm clock, not a nine-minute subscription "
    "you keep renewing from under the blanket."
)


def main():
    """Write the line to /output/entry.txt and sanity-check the gate."""
    line = LINE.strip()
    # Gate: UTF-8 text of 1 to 139 characters, not only white space, one line.
    assert 1 <= len(line) <= 139, "entry must be 1-139 characters, got %d" % len(line)
    assert "\n" not in line and "\r" not in line, "entry must be a single line"
    assert line.strip(), "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    tmp_path = "/output/entry.txt.tmp"
    with open(tmp_path, "w", encoding="utf-8") as f:
        f.write(line)
    os.replace(tmp_path, "/output/entry.txt")
    with open("/output/entry.txt", encoding="utf-8") as f:
        written = f.read()
    assert written == line, "entry.txt readback mismatch: %r" % written
    print("Wrote %d characters to /output/entry.txt" % len(line))
    print(line)


if __name__ == "__main__":
    main()
