import importlib

module = importlib.import_module("37_rotate_string")

def test_rotate_two_positions():
    assert module.rotate_string("abcdef", 2) == "efabcd"

def test_rotate_one_position():
    assert module.rotate_string("hello", 1) == "ohell"

def test_zero_rotation():
    assert module.rotate_string("python", 0) == "python"

def test_empty_string():
    assert module.rotate_string("", 2) == ""