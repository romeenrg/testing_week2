import pytest
from lib.errors_present import *

def test_error_already_wrapped():
    content = Present()
    content.wrap('bello')

    with pytest.raises(Exception) as e:
        content.wrap('')
    error_message = str(e.value)
    assert error_message == 'All contents has already been wrapped.'

def test_error_none_to_unwrap():
    content = Present()

    with pytest.raises(Exception) as e:
        content.unwrap()
    error_message = str(e.value)
    assert error_message == 'No contents have been wrapped.'