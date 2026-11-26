# AI Assistance Log

## Prompt 1 — Word tokenization and stats function
**Prompt:** "Write a small Python function using `collections.Counter` to compute total word count, average word length, and top N words from a string."
**What it produced:** A quick function splitting on whitespace (`text.split()`) and returning `Counter(words).most_common(n)`.
**Changed / rejected and why:** Rejected raw `text.split()` because punctuation like `hello,` and `hello!` were counted as separate words and uppercase/lowercase didn't merge. Replaced it with a lowercase regex (`[a-z0-9']+`) plus `.strip("'")`, and added deterministic alphabetical tie-breaking on equal counts.
**Verification:** Ran `pytest` cases `test_normal_text_stats` and `test_punctuation_and_casing` against mixed-case and punctuated strings.

## Prompt 2 — File validation and CLI wrapper
**Prompt:** "Add an `argparse` CLI around `compute_stats` that validates missing files, directories, and empty files with clean stderr messages."
**What it produced:** An `argparse` script with `os.path.exists` checks and `sys.exit(1)` inside helper functions.
**Changed / rejected and why:** Rejected calling `sys.exit(1)` directly inside helper functions because it makes unit testing awkward. Moved file checks into `load_text()` raising `FileNotFoundError` / `ValueError`, caught them once in `main()`, and added a UTF-8 decode guard plus `--min-length` filtering.
**Verification:** Tested missing files, whitespace-only files, directories, invalid `--top 0`, and binary bytes via `pytest` (`7 passed`) and ran `python src/text_stats.py sample.txt`.

## Prompt 3 — Environment check script and tests
**Prompt:** "Write a minimal `env_check.py` using `importlib.metadata` and 7 pytest cases covering normal, empty, and invalid inputs."
**What it produced:** A script printing Python and `pytest` versions, plus tests assuming `pytest` automatically finds `src/` on `sys.path`.
**Changed / rejected and why:** Adjusted the test header to prepend the repo root to `sys.path` so both `pytest` and `python -m pytest` resolve `src.text_stats` without editable installs, and fixed a tie-count ambiguity in the `--min-length` test input.
**Verification:** Ran `python env_check.py` and `python -m pytest -v` inside the fresh `.venv` after pinning `requirements.txt`.

## Responsible Use
- **Never paste into an assistant:** API keys, passwords, `.env` files, private keys, internal URLs/credentials, or real customer/PII data.
- **How generated code is checked:** Read every line for hidden edge cases, check error paths manually, and run automated `pytest` checks covering valid, empty, and malformed inputs before committing.
