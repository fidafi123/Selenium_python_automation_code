import pytest

@pytest.mark.sanity
def test_Login():
    print("Login Successful!")

@pytest.mark.skip
def test_Logoff():
    print("Logoff Successful!")

@pytest.mark.regression
def test_Calculation():
    assert 2 + 2 ==4

@pytest.mark.xfail
def test_fail():
    assert 2 + 2 == 6