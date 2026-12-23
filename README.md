# UTC Stamp Normalizer

Convert offset-aware ISO 8601 timestamps to UTC for consistent sorting and storage.

```
python utc_normalize.py '2026-01-01T12:30:00+05:30' '2026-01-01T07:00:00Z'
python -m unittest -v
```

Or supply timestamps via stdin, one per line. The input must include a numeric UTC offset or Z. Naive/local timestamps and date-only values are rejected: choosing a time zone implicitly can corrupt records. The CLI emits one line-delimited JSON result per input; exit 1 if any row fails. Blank stdin lines are ignored. Microseconds are preserved when present.

Python 3.10+ with no dependencies. MIT licensed.
