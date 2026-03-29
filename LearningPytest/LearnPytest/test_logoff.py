import pytest

def test_Login():
    print("Login Successful!")

def test_Logoff():
    print("Logoff Successful!")

#markers
@pytest.mark.sanity
def test_Calculation():
    assert 2 + 2 ==4