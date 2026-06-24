#!/usr/bin/env python3
"""
token-cost: estimate token count and $ cost of a prompt across multiple
LLM providers, from your terminal, in one shot.

Usage:
    python token_cost.py "your prompt here"
    python token_cost.py -f prompt.txt
    cat prompt.txt | python token_cost.py
    python token_cost.py "..." --output-ratio 1.0   # assume reply ~= prompt length
"""
from __future__ import annotations

import argparse
import sys

try:
    import tiktoken
    _ENC = tiktoken.get_encoding("cl100k_base")
except ImportError:
    _ENC = None

# $ per 1,000,000 tokens: (input, output). These move fast — check provider
# pricing pages before trusting this for anything but a ballpark.
# Last checked: 2026-06
PRICING = {
    "gpt-4o": (2.50, 10.00),
    "gpt-4o-mini": (0.15, 0.60),
    "claude-opus-4.7": (15.00, 75.00),
    "claude-sonnet-4.6": (3.00, 15.00),
    "claude-haiku-4.5": (0.80, 4.00),
    "gemini-2.5-pro": (1.25, 10.00),
    "gemini-2.5-flash": (0.075, 0.30),
}


def count_tokens(text: str) -> int:
    if _ENC:
        return len(_ENC.encode(text))
    # crude fallback if tiktoken isn't installed: ~4 chars/token for English
    return max(1, len(text) // 4)


def main():
    parser = argparse.ArgumentParser(description="Estimate token count & cost across LLM providers.")
    parser.add_argument("text", nargs="?", help="Prompt text (or pipe via stdin)")
    parser.add_argument("-f", "--file", help="Read prompt from a file")
    parser.add_argument(
        "--output-ratio", type=float, default=0.5,
        help="Assumed output tokens as a ratio of input tokens (default: 0.5)",
    )
    args = parser.parse_args()

    if args.file:
        with open(args.file, encoding="utf-8") as fh:
            text = fh.read()
    elif args.text:
        text = args.text
    elif not sys.stdin.isatty():
        text = sys.stdin.read()
    else:
        parser.error("Provide text, --file <path>, or pipe input via stdin.")

    n_in = count_tokens(text)
    n_out = int(n_in * args.output_ratio)

    if _ENC is None:
        print(
            "note: tiktoken not installed, using a rough chars/4 estimate "
            "(pip install tiktoken for accurate counts)\n"
        )

    print(f"input tokens (approx): {n_in:,}")
    print(f"assumed output tokens: {n_out:,}  (--output-ratio {args.output_ratio})\n")

    print(f"{'model':<20}{'input $':>10}{'output $':>10}{'total $':>10}")
    for model, (in_price, out_price) in PRICING.items():
        cost_in = n_in / 1_000_000 * in_price
        cost_out = n_out / 1_000_000 * out_price
        print(f"{model:<20}{cost_in:>10.5f}{cost_out:>10.5f}{cost_in + cost_out:>10.5f}")


if __name__ == "__main__":
    main()