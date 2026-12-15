import importlib

module = importlib.import_module("38_missing_number_xor")

def test_missing_middle():
    assert module.missing_number([1, 2, 4, 5]) == 3

def test_missing_first():
    assert module.missing_number([2, 3, 4, 5]) == 1

def test_missing_last():
    assert module.missing_number([1, 2, 3, 4]) == 5

def test_empty_list():
    assert module.missing_number([]) == 1