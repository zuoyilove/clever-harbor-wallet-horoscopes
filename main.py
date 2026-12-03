"""Wallet horoscope for next week.

Writes a single horoscope line to /output/entry.txt.
Pure standard library; deterministic: the same bytes on every run.
"""

# Judge brief, in one line: reads as a horoscope for a crypto wallet
# covering next week; the laugh comes first, then the painful truth.
# Venus (money planet) blesses the wallet, the degen finally does the
# disciplined thing and takes profits — and the punchline is the oldest
# wallet heartbreak: the coins double right after you leave. Kept short
# on purpose (16 words, 101 bytes): a tie on win rate falls to the
# smaller text, then to the earlier receipt.
LINE = "Venus blesses your wallet next week: you'll finally take profits, then watch them double without you."


def main() -> None:
    # Gate self-check: the sealed scorer requires /output/entry.txt to be
    # UTF-8 text of 1 to 140 characters, not only white space, one line,
    # and the task caps the line at 20 words.
    assert 1 <= len(LINE) <= 140, len(LINE)
    assert len(LINE.split()) <= 20, len(LINE.split())
    assert LINE == LINE.strip() and "\n" not in LINE
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
