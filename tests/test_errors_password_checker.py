import pytest
from lib.errors_password_checker import *

def test_password_good_length():
    password = PasswordChecker()
    result = password.check('1230Romeen')
    assert result == True
    


def test_password_bad_length():
    password = PasswordChecker()
    with pytest.raises(Exception) as e:
        password.check('Romeen')
    error_msg = str(e.value)

    assert error_msg == 'Invalid password, must be 8+ characters.'
    