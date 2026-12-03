import os
import sys

LINE = "Your stars say: the airdrop you farmed 11 months lands Tuesday, worth $3.17, and you will still tell everyone."

MIN_CHARS = 1
MAX_CHARS = 140
MAX_WORDS = 20


def main():
    text = LINE
    chars = len(text)
    words = len(text.split())
    if not (MIN_CHARS <= chars <= MAX_CHARS):
        print(f"gate fail: {chars} characters, need {MIN_CHARS}-{MAX_CHARS}", file=sys.stderr)
        return 1
    if words > MAX_WORDS:
        print(f"gate fail: {words} words, max {MAX_WORDS}", file=sys.stderr)
        return 1
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    print(text)
    print(f"gate ok: {chars} chars, {words} words")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
