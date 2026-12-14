# Lake Level Report Helper

Small standard-library tools for daily lake-level reporting: parse readings, compute daily/weekly/monthly change, flag missing days, and format a plain-text summary suitable for hydrological reports.

## Usage

```python
from lake_level import summarize
readings=[("2026-12-01",12.40),("2026-12-02",12.42),("2026-12-03",12.41)]
print(summarize(readings))
```

## License
MIT
