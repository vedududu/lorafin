# lorafin

> **Status: in progress.** Setup (F0) done. Next: writing the exam (F1). No results yet.
Can a small open model, fine-tuned with LoRA, turn plain-English banking questions into correct SQL? And how close does it get to a 120B model?

lorafin fine-tunes **Qwen2.5-Coder-1.5B-Instruct** with LoRA and compares it on a frozen exam with the untouched 1.5B model and with **openai/gpt-oss-120b**, the model my earlier project [LedgerMind](https://github.com/vedududu/LedgerMind) uses.

## Plan

| Phase | What | Status |
|---|---|---|
| F0 | Setup: environment, database, Kaggle GPU | in progress |
| F1 | Write and freeze a 150-question exam before any training | not started |
| F2 | Scorer + baselines (untouched 1.5B, gpt-oss-120b) | not started |
| F3 | Training data (up to 3,000 pairs), leak check, hand-checked error rate | not started |
| F4 | LoRA training on Kaggle with 500, 1,500 and 3,000 examples | not started |
| F5 | Evaluation on the frozen exam, mistakes sorted by type | not started |
| F6 | 4-bit version on a laptop with Ollama: speed and score | not started |
| F7 | Option in LedgerMind to use the fine-tuned model | not started |
| F8 | Write-up: results, what failed, limits | not started |

## Rules this project follows

- The exam is written and committed before any training, and never changed after.
- The exam is never used for tuning. A separate practice set is.
- LedgerMind's 91 evaluation questions are never used as training data.
- Every number is reported as measured.

## Run it (Windows, Python 3.12)

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python src\unpack_db.py
python src\check_db.py
```

From phase F2 on, copy `.env.example` to `.env` and add a Groq API key.

## Data

The bank database (SQLite, 10 tables) comes from LedgerMind. It is based on the PKDD'99 financial dataset (the "Berka" dataset): real, anonymised data from a Czech bank, with dates moved forward 28 years and amounts relabelled as rupees (not converted). The `merchants` and `card_payments` tables are made up.

Only the compressed `data/ledgermind.db.xz` is stored here. After unpacking, `data/ledgermind.db` should have this SHA-256:
`9867e56f3c24f84ace36c800e0a66f054a30af6420a31e274742b0bc20dafea0`