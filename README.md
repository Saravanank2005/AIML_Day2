# Text Stats CLI

Small CLI tool that reads a UTF-8 text file, cleans and tokenizes words, validates missing/empty/invalid inputs, and prints word count, unique words, line count, average word length, and top words.
Use `env_check.py` to confirm the pinned environment, `src/text_stats.py` to analyze a file, and `pytest` to verify normal and error cases.

## Setup
```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1        # macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
python env_check.py
```

## Run
```powershell
python src/text_stats.py sample.txt
python src/text_stats.py sample.txt --top 3 --min-length 4
```

## Run Tests
```powershell
python -m pytest -v
```

## Sample Output
```text
File: sample.txt
Words: 41
Unique words: 35
Lines: 4
Average word length: 5.00
Top 5 words:
  1. and (3)
  2. python (2)
  3. small (2)
  4. test (2)
  5. tools (2)
```

## Responsible Use
Never paste secrets, credentials, or customer data into an AI assistant; review all generated code and verify edge cases with tests (see [AI_ASSIST_LOG.md](AI_ASSIST_LOG.md)).
