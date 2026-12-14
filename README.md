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

## Context

Daily lake-level reporting underpins flood awareness, navigation, hydropower and shoreline planning around large lakes such as Lake Victoria. Readings often arrive as gauge observations that must be checked for missing days and turned into a short, consistent summary for engineers and decision-makers. This helper keeps that routine reproducible: the same readings always produce the same plain-text report.

## Example

```bash
python examples/daily_report.py
```

## Testing

```bash
PYTHONPATH=. pytest -q
```

CI runs the tests on Python 3.10–3.12. See [CONTRIBUTING.md](CONTRIBUTING.md).
