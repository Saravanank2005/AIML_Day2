import argparse
import re
import sys
from collections import Counter
from pathlib import Path


def extract_words(text, min_length=1):
    # Match alphanumeric tokens and internal apostrophes, then trim edge quotes
    raw = re.findall(r"[a-z0-9']+", text.lower())
    words = []
    for token in raw:
        cleaned = token.strip("'")
        if len(cleaned) >= min_length:
            words.append(cleaned)
    return words


def load_text(file_path):
    path = Path(file_path)
    if not path.exists():
        raise FileNotFoundError(f"File not found: {file_path}")
    if not path.is_file():
        raise ValueError(f"Path is not a file: {file_path}")

    try:
        text = path.read_text(encoding="utf-8")
    except UnicodeDecodeError as exc:
        raise ValueError(f"File is not valid UTF-8 text: {file_path}") from exc

    if not text.strip():
        raise ValueError(f"File is empty: {file_path}")
    return text


def compute_stats(text, top_n=5, min_length=1):
    if top_n < 1:
        raise ValueError("--top must be at least 1")
    if min_length < 1:
        raise ValueError("--min-length must be at least 1")

    words = extract_words(text, min_length=min_length)
    if not words:
        raise ValueError("No matching words found in input")

    counts = Counter(words)
    avg_len = sum(len(w) for w in words) / len(words)
    ranked = sorted(counts.items(), key=lambda item: (-item[1], item[0]))
    return {
        "word_count": len(words),
        "unique_words": len(counts),
        "line_count": len(text.splitlines()),
        "avg_word_length": round(avg_len, 2),
        "top_words": ranked[:top_n],
    }


def build_parser():
    parser = argparse.ArgumentParser(
        description="Print word count, top words, and average word length for a text file."
    )
    parser.add_argument("file", help="Path to the input text file")
    parser.add_argument("--top", type=int, default=5, help="Number of top words to show (default: 5)")
    parser.add_argument(
        "--min-length",
        type=int,
        default=1,
        help="Ignore words shorter than this length (default: 1)",
    )
    return parser


def main(argv=None):
    args = build_parser().parse_args(argv)
    try:
        text = load_text(args.file)
        stats = compute_stats(text, top_n=args.top, min_length=args.min_length)
    except (OSError, ValueError) as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 1

    print(f"File: {args.file}")
    print(f"Words: {stats['word_count']}")
    print(f"Unique words: {stats['unique_words']}")
    print(f"Lines: {stats['line_count']}")
    print(f"Average word length: {stats['avg_word_length']:.2f}")
    print(f"Top {len(stats['top_words'])} words:")
    for rank, (word, count) in enumerate(stats["top_words"], start=1):
        print(f"  {rank}. {word} ({count})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
