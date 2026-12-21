"""Unpack data/ledgermind.db.xz into data/ledgermind.db."""
import lzma
import shutil
from pathlib import Path

DATA = Path(__file__).resolve().parent.parent / "data"
SOURCE = DATA / "ledgermind.db.xz"
TARGET = DATA / "ledgermind.db"

TEMP = DATA / "ledgermind.tmp.db"
if TARGET.exists():
    print(f"Already unpacked: {TARGET}")
else:
    with lzma.open(SOURCE) as packed, open(TEMP, "wb") as unpacked:
        shutil.copyfileobj(packed, unpacked)
    TEMP.replace(TARGET)
    print(f"Unpacked to {TARGET}")
print(f"Size: {TARGET.stat().st_size:,} bytes")    