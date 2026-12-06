#!/usr/bin/env python3
"""Indonesia in One Line.

An entry for the make.fun competition
"Indonesia in One Line"
(u-rainaaprilia-indonesia-in-one-line-13ce195d).

Running this program prints Indonesia in a single line: the scale
first (280 million people, 17,000 islands, 700 languages), then the
glue — "Sudah makan?" ("Have you eaten?"), the question Indonesians
ask instead of "how are you", the way care is expressed across the
whole archipelago. Final polish: "one question", not "one phrase" —
"Sudah makan?" is a question, and naming it as one sets up the quote.
"""

LINE = (
    "280 million people, 17,000 islands, 700 languages \u2014 and one "
    "question that holds it all together: 'Sudah makan?'"
)


def indonesia_in_one_line() -> str:
    """Return Indonesia, in one line."""
    return LINE


def main() -> None:
    print(indonesia_in_one_line())


if __name__ == "__main__":
    main()
