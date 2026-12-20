# CONTRACT — strx cohort

Cohort: strx

## Shared names
- `shout(text: str) -> str` — returns `text.upper()`
- `whisper(text: str) -> str` — returns `text.lower()`

Both are pure functions on `str`.

## Parts

### Part 1 — shout
- Module: `strx/shout.py`
- Export: `shout`
- Test file: `tests/test_shout.py`
- Tests: `test_shout_uppercases`, `test_shout_empty`, `test_shout_mixed`

### Part 2 — whisper
- Module: `strx/whisper.py`
- Export: `whisper`
- Test file: `tests/test_whisper.py`
- Tests: `test_whisper_lowercases`, `test_whisper_empty`, `test_whisper_mixed`

## JOIN
- `strx/__init__.py` imports `shout` from `strx.shout` and `whisper` from `strx.whisper`

## Notes
- No test bodies in this file.
