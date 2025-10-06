from lib.classes_string_builder import *

def test_add_two_string_works():
    object = StringBuilder()
    object.add('Hello')
    object.add(' World')
    assert object.output() == 'Hello World'


def test_empty_string_works():
    object = StringBuilder()
    object.add('Hello')
    object.add('')
    assert object.output() == 'Hello'

def test_string_space_works():
    object = StringBuilder()
    object.add('Hello')
    object.add(' ')
    assert object.output() == 'Hello '

def test_integer_converts_and_adds():
    object = StringBuilder()
    object.add('Hello ')
    object.add(1)
    assert object.output() == 'Hello 1'

def test_correct_length():
    object = StringBuilder()
    object.add('Hello World')
    assert object.size() == 11