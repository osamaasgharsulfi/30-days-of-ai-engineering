"""Count text tokens with tiktoken and optionally estimate input-token cost."""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

import tiktoken


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description=(
            "Count text tokens using a tiktoken encoding. Optionally estimate "
            "input cost using a price per one million tokens."
        )
    )
    source = parser.add_mutually_exclusive_group(required=True)
    source.add_argument("--text", help="Text to tokenize.")
    source.add_argument("--file", type=Path, help="UTF-8 text file to tokenize.")
    parser.add_argument(
        "--encoding",
        default="o200k_base",
        help="tiktoken encoding name (default: o200k_base).",
    )
    parser.add_argument(
        "--input-price-per-million",
        type=float,
        default=None,
        metavar="PRICE",
        help="Optional input price per 1,000,000 tokens in your billing currency.",
    )
    return parser.parse_args()


def load_text(args: argparse.Namespace) -> str:
    if args.text is not None:
        return args.text

    assert args.file is not None
    try:
        return args.file.read_text(encoding="utf-8")
    except OSError as exc:
        raise SystemExit(f"Could not read '{args.file}': {exc}") from exc


def main() -> int:
    args = parse_args()

    if args.input_price_per_million is not None and args.input_price_per_million < 0:
        print("Error: input price cannot be negative.", file=sys.stderr)
        return 2

    text = load_text(args)

    try:
        encoding = tiktoken.get_encoding(args.encoding)
    except ValueError as exc:
        available = ", ".join(tiktoken.list_encoding_names())
        print(
            f"Unknown encoding '{args.encoding}'. Available encodings: {available}",
            file=sys.stderr,
        )
        return 2

    token_count = len(encoding.encode(text))
    print(f"Encoding: {args.encoding}")
    print(f"Characters: {len(text)}")
    print(f"Tokens: {token_count}")

    if args.input_price_per_million is not None:
        estimated_cost = token_count / 1_000_000 * args.input_price_per_million
        print(f"Estimated input cost: {estimated_cost:.8f}")
        print("Note: estimate excludes output tokens and provider-specific billing rules.")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
