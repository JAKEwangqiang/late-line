"""Late Line, Big Laugh — the funniest excuse for being late to work."""

import os


def line():
    """Return the entry line."""
    # The alarm, the coffee and the motivation conspired against me.
    return "Sorry I'm late: my alarm clock, my coffee machine and my motivation held a meeting and voted to start the day without me."


def main():
    """Print the entry and write it to /output/entry.txt for the grader."""
    text = line()
    print(text)
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()


# Entry ready for the Dec-3 batch.
