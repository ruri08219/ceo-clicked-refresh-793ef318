"""Print one three-word production outage alert to /output/entry.txt."""

import os
import sys

ALERT = "CEO Clicked Refresh (the load balancer believed him)"
OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 140


def write_alert(text):
    folder = os.path.dirname(OUTPUT_PATH)
    os.makedirs(folder, exist_ok=True)
    tmp_path = OUTPUT_PATH + ".tmp"
    with open(tmp_path, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)
    os.chmod(tmp_path, 0o644)
    os.replace(tmp_path, OUTPUT_PATH)


def check_form(text):
    if "\n" in text or "\r" in text:
        sys.exit("alert must be a single line")
    headline, sep, reason = text.partition(" (")
    if not sep or not reason.endswith(")"):
        sys.exit("alert needs a parenthetical reason at the end")
    if len(headline.split()) != 3:
        sys.exit("headline must be exactly three words")
    if not reason[:-1].strip():
        sys.exit("parenthetical reason is empty")


def main():
    if not ALERT.strip():
        sys.exit("alert is empty")
    if len(ALERT) > MAX_CHARS:
        sys.exit("alert is longer than 140 characters")
    check_form(ALERT)
    write_alert(ALERT)


if __name__ == "__main__":
    main()
