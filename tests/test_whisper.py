from strx.whisper import whisper


def test_whisper_lowercases():
    assert whisper("HELLO") == "hello"


def test_whisper_empty():
    assert whisper("") == ""


def test_whisper_mixed():
    assert whisper("Hi There 42") == "hi there 42"
