# lorafin notes

## F0: Setup (21–24 Dec 2026)

**What I did**
- Created `data/` and `src/`, a `.gitignore`, and a Python 3.12.2 virtual environment (`.venv`).
- Copied `data/ledgermind.db.xz` from LedgerMind. Wrote `src/unpack_db.py` (safe to re-run; writes to a temporary file, then renames it) and `src/check_db.py` (SHA-256 fingerprint and row counts, opened read-only).
- Put the Groq key in `.env` (ignored by git), committed `.env.example`, started `requirements.txt`.
- Wrote an "in progress" README and pushed to GitHub.
- Set up Kaggle (phone verified) and tested the GPU.

**Why**
- `.gitignore` came first, so the 108 MB database, the key and `.venv` could never reach git.
- The SHA-256 proves every later score is measured on the same database.
- Python 3.12 is named explicitly because this laptop's default is 3.14.

**What broke**
- First commit had 7 of 8 files: `README.md` was never saved. The second commit added it empty (0 bytes). The third commit filled it in. Lesson: check `git status` and `git diff --staged --stat` before every commit.
- `unpack_db.py`: imports pasted twice, the size line indented into the `else` block, then the size line deleted while editing. Also found that a crash mid-unpack would leave a half-written file that the script treats as finished. Fixed by writing to `ledgermind.tmp.db` and renaming it at the end.
- Windows created `desktop.ini` in the project; added it to `.gitignore`.

**Numbers**
- `ledgermind.db.xz`: 17,345,580 bytes. `ledgermind.db`: 108,269,568 bytes.
- SHA-256 of `ledgermind.db`: `9867e56f3c24f84ace36c800e0a66f054a30af6420a31e274742b0bc20dafea0`
- 10 tables: account_users 5,369 · accounts 4,500 · card_payments 8,036 · cards 892 · clients 5,369 · districts 77 · loans 682 · merchants 20 · standing_orders 6,471 · transactions 1,056,320
- Laptop: Python 3.12.2, python-dotenv 1.2.4
- Kaggle: 2× Tesla T4, 15,360 MiB each (PyTorch reports 15.6 GB), PyTorch 2.11.0+cu130, CUDA 13.0, driver 580.178.04, GPU quota 30 hours/week
- Time: F0 took 4 days against 1 planned.