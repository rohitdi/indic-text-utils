"""CLI entry point for indic-text-utils."""

import argparse
import sys

from .demo import run_demo_server
from .normalize import normalize_indic_text
from .numbers import format_indian_number, number_to_indian_words
from .transliterate import from_roman, to_roman


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="indic-text", description="Kannada & Hindi text/number utilities.")
    sub = parser.add_subparsers(dest="cmd", required=True)

    p1 = sub.add_parser("to-roman", help="Transliterate Kannada/Hindi text to Roman.")
    p1.add_argument("text")

    p2 = sub.add_parser("from-roman", help="Transliterate Roman text to Kannada or Hindi.")
    p2.add_argument("text")
    p2.add_argument("--lang", choices=["kn", "hi"], default="kn")

    p3 = sub.add_parser("num-words", help="Convert integer to Indian numbering words.")
    p3.add_argument("number", type=int)
    p3.add_argument("--lang", choices=["en", "kn", "hi"], default="en")

    p4 = sub.add_parser("format-num", help="Format number with Indian commas (1,23,45,678).")
    p4.add_argument("number", type=float)

    p5 = sub.add_parser("normalize", help="Normalize Indic text (NFC, spaces, digits).")
    p5.add_argument("text")
    p5.add_argument("--keep-indic-digits", action="store_true")

    p6 = sub.add_parser("demo", help="Start tiny local web demo.")
    p6.add_argument("--port", type=int, default=8080)
    return parser


def main(argv: list[str] | None = None) -> int:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    parser = build_parser()
    args = parser.parse_args(argv)

    if args.cmd == "to-roman":
        print(to_roman(args.text))
    elif args.cmd == "from-roman":
        print(from_roman(args.text, lang=args.lang))
    elif args.cmd == "num-words":
        print(number_to_indian_words(args.number, lang=args.lang))
    elif args.cmd == "format-num":
        val = int(args.number) if args.number.is_integer() else args.number
        print(format_indian_number(val))
    elif args.cmd == "normalize":
        print(normalize_indic_text(args.text, ascii_digits=not args.keep_indic_digits))
    elif args.cmd == "demo":
        run_demo_server(port=args.port)
    return 0


if __name__ == "__main__":
    sys.exit(main())
