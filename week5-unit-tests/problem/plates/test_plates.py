from plates import is_valid

def test_is_valid():
    assert is_valid("CS50") == True

def test_is_not_valid():
    assert is_valid("CS05") == False
    assert is_valid("CS50P") == False
    assert is_valid("PI3.14") == False
    assert is_valid("H") == False
    assert is_valid("OUTATIME") == False
    assert is_valid("1A23") == False
    assert is_valid("A123") == False
    assert is_valid("22TATIME") == False
