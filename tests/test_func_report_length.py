from lib.func_report_length import *

def test_short_string_given():
    result = report_length('Hello World')
    assert result == f'This string was 11 characters long.'

def test_long_string_given():
    result = report_length('Hello World, how are we doing today? What a beautiful day.')
    assert result == f'This string was 58 characters long.'


def test_one_character_length():
    result = report_length('A')
    assert result == f'This string was 1 character long.'


def test_space_given():
    result = report_length(" ")
    assert result == f'This string was 1 character long.'

def test_integer_given():
    result = report_length(3)
    assert result == f'This string was 1 character long.'


