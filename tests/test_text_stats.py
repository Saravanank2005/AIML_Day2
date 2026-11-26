import sys
from pathlib import Path

import pytest

# Allow running either `pytest` or `python -m pytest` from the repo root
ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from src.text_stats import compute_stats, load_text, main


def test_normal_text_stats():
    stats = compute_stats("Apple banana apple\ncherry apple banana", top_n=2)
    assert stats["word_count"] == 6
    assert stats["unique_words"] == 3
    assert stats["line_count"] == 2
    assert stats["avg_word_length"] == 5.5
    assert stats["top_words"] == [("apple", 3), ("banana", 2)]


def test_punctuation_and_casing():
    stats = compute_stats("Hello, HELLO! Don't stop—'hello'?")
    assert stats["word_count"] == 5
    assert stats["top_words"][0] == ("hello", 3)
    assert ("don't", 1) in stats["top_words"]


def test_min_length_and_top_options(tmp_path):
    sample = tmp_path / "notes.txt"
    sample.write_text("a bb ccc dddd dddd dddd ccc", encoding="utf-8")

    stats = compute_stats(load_text(sample), top_n=1, min_length=3)
    assert stats["word_count"] == 5
    assert stats["top_words"] == [("dddd", 3)]


def test_missing_file_returns_error(capsys, tmp_path):
    missing = tmp_path / "nope.txt"
    code = main([str(missing)])
    captured = capsys.readouterr()

    assert code == 1
    assert "File not found" in captured.err


def test_empty_file_returns_error(capsys, tmp_path):
    empty = tmp_path / "empty.txt"
    empty.write_text("   \n\t ", encoding="utf-8")

    code = main([str(empty)])
    captured = capsys.readouterr()

    assert code == 1
    assert "File is empty" in captured.err


def test_directory_and_invalid_flags(capsys, tmp_path):
    code_dir = main([str(tmp_path)])
    err_dir = capsys.readouterr().err
    assert code_dir == 1
    assert "not a file" in err_dir

    sample = tmp_path / "ok.txt"
    sample.write_text("some words here", encoding="utf-8")
    code_flag = main([str(sample), "--top", "0"])
    err_flag = capsys.readouterr().err
    assert code_flag == 1
    assert "--top must be at least 1" in err_flag


def test_non_utf8_and_punctuation_only_file(tmp_path):
    binary_file = tmp_path / "bad.bin"
    binary_file.write_bytes(b"\xff\xfe\x00\x80")
    with pytest.raises(ValueError, match="not valid UTF-8"):
        load_text(binary_file)

    punct_only = tmp_path / "punct.txt"
    punct_only.write_text("... --- !!!", encoding="utf-8")
    with pytest.raises(ValueError, match="No matching words"):
        compute_stats(load_text(punct_only))
