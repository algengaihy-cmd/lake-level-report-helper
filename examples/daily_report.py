"""Print a daily lake-level report. Run from the repo root:

    python examples/daily_report.py
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from lake_level import summarize

readings = [11.42, 11.45, 11.44, 11.47]
print(summarize(readings))
