import pytest
from lib.classes_reminder import *

def test_remind_the_user_to_do():
    reminder = Reminder('Kay')
    reminder.remind_me_to('Walk the dog')
    result = reminder.remind()
    result == 'Walk the dog, Kay!'

def test_reminder():
    reminder = Reminder('Romeen')
    with pytest.raises(Exception) as e:
        reminder.remind()
    error_message = str(e.value)
    assert error_message == 'No reminder set!'