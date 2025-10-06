from lib.func_add_five import * # imports the function we want to test first

def test_add_five_returns_eight_for_three(): #creates the test
    result = add_five(3) #runs test with argument 3
    assert result == 8 #assert that for this exmaple it should return 8