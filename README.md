# UTC Stamp Normalizer

Normalize timestamps with explicit offsets before storing or sorting events from different source systems. It refuses to guess the time zone of a naive timestamp.

```sh
python utc_normalize.py '2026-01-01T12:30:00+05:30' '2026-01-01T07:00:00Z'
```

Both inputs describe the same instant, and the output is newline-delimited JSON:

```json
{"line": 1, "utc": "2026-01-01T07:00:00Z"}
{"line": 2, "utc": "2026-01-01T07:00:00Z"}
```

You can also pipe one timestamp per line via stdin; blank lines are ignored.

## Accepted timestamps

Full ISO calendar date and time separated by T or one space, with seconds and optional 1–6 fractional digits, followed by Z or a numeric ±HH:MM UTC offset. The UTC result preserves microseconds (trailing zeroes may be normalized). Date-only or offset-free inputs are invalid. There are no named-time-zone or leap-second interpretations.

Input records are numbered in input order (nonblank items for stdin). Each result contains either utc or error; exit status is 1 when any item fails, so a mixed successful/failed stream is still useful for cleaning.

```sh
python -m unittest -v
```

Python 3.10+, standard library only. MIT licensed.
