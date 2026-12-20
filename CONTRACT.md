# CONTRACT of the strx cohort

## Package strx

### Shared
- `shout(text: str) -> str` returns text.upper()
- `whisper(text: str) -> str` returns text.lower()

Both are pure functions on str.

### Part 1
- Module `strx/shout.py` exports `shout`
- Tests in `tests/test_shout.py`: `test_shout_uppercases`, `test_shout_empty`, `test_shout_mixed`

### Part 2
- Module `strx/whisper.py` exports `whisper`
- Tests in `tests/test_whisper.py`: `test_whisper_lowercases`, `test_whisper_empty`, `test_whisper_mixed`

### JOIN
- `strx/__init__.py` imports `shout` from `strx.shout` and `whisper` from `strx.whisper`

### Notes
- No test bodies in this file.
