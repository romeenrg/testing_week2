from lib.func_greet import *


def test_greet():
    result = greet('Romeen')
    assert result == 'Hello, Romeen!'