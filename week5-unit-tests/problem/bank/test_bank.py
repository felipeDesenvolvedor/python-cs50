from bank import value

def test_bank_hello():
    assert value("Hello") == 0

def test_bank_hello_newman():
    assert value("Hello, Newman") == 0

def test_bank_how():
    assert value("How you doing?") == 20

def test_bank_what():
    assert value("What's happening?") == 100