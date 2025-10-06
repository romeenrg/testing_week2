import pytest
from lib.house import *

def test_add_number_and_colour():
    house = House(21,'white')
    assert house.get_details() == 'House number 21 has 2 floors and a white door'


def test_change_colour():
    house = House(33,'white')
    house.repaint('black')
    assert house.get_details() == 'House number 33 has 2 floors and a black door'

def test_same_colour_in_repaint():
    house = House(33,'white')
    

    with pytest.raises(Exception) as e:
        house.repaint('white')
    
    error_message = str(e.value)
    assert error_message == 'cannot repaint same colour'

# def test_non_integer_given():
#     pass

# def test_error_datatype():
#     pass