from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CORPUS = ROOT / "corpus"
DATA = ROOT / "data"
OUT = ROOT / "out"

# The search stops here: SN 185, the oldest generally accepted supernova record.
CUTOFF_YEAR = 185
