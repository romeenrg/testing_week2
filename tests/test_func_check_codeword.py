from lib.func_check_codeword import *

def test_correct_codeword():
    result = check_codeword('horse')
    assert result == 'Correct! Come in.'


def test_incorrect_codeword():
    result = check_codeword('not even close')    
    assert result == 'WRONG!'

def test_first_letter_close():
    result = check_codeword('hello')
    assert result == 'WRONG!'

def test_last_letter_close():
    result = check_codeword('purse')
    assert result == 'WRONG!'

def test_close():
    result = check_codeword('house')
    assert result == 'Close, but nope.'
