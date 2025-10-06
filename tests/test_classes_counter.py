from lib.classes_counter import *

def test_counter_positive_integer_number():
    count = Counter()
    count.add(5)
    assert count.report() == "Counted to 5 so far."

def test_counter_negative_integer_number():
    count = Counter()
    count.add(-1)
    assert count.report() == "Counted to -1 so far."

def test_counter_float_number():
    count = Counter()
    count.add(1.5)
    assert count.report() == 'Counted to 1.5 so far.'


# def test_counter_string():
#     count = Counter()
#     count.add('hello')
#     pass