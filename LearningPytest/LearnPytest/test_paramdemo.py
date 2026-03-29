import pytest

@pytest.fixture(params=["a", "b"])
def demo_fixture(request):
    print(request.param)


def test_Login(demo_fixture):
    print("Login Successful!")

# def test_Logoff():
#     print("Logoff Successful!")
#
# #markers
# @pytest.mark.sanity
# def test_Calculation():
#     assert 2 + 2 ==4