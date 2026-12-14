"""Print a daily lake-level report. Run from the repo root:

    python examples/daily_report.py
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from lake_level import summarize

readings = [
    ("2026-01-01", 11.42),
    ("2026-01-02", 11.45),
    ("2026-01-03", 11.44),
    ("2026-01-05", 11.47),
]
print(summarize(readings))
