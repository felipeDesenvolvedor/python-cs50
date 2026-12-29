from meal import convert

def test_convert():
    assert convert("7:30") == 7.5
    assert convert("13:00") == 13
    assert convert("18:32") == 18 + 32 / 60
    assert convert("11:11") == 11 + 11 / 60