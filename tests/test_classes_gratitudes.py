from lib.classes_gratitudes import *

def test_add_one_gratitude():
    object = Gratitudes()
    object.add('a roof over our heads.')
    assert object.format() == 'Be grateful for: a roof over our heads.'

def test_add_x_gratitude():
    object = Gratitudes()
    object.add('a roof over our heads')
    object.add('food on our plate')
    object.add('a car')
    assert object.format() == 'Be grateful for: a roof over our heads, food on our plate, a car'