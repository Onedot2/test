from strx.shout import shout


def test_shout_uppercases():
    assert shout("hello") == "HELLO"


def test_shout_empty():
    assert shout("") == ""


def test_shout_mixed():
    assert shout("Hi There 42") == "HI THERE 42"
