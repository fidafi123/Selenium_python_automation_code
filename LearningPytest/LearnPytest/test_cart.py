import pytest
##moving fixture block to conftest.py file so that it can be shared among all files as per the requirements
# @pytest.fixture
# def tc_setup():
#     print("Launch browser")
#     print("Login")
#     print("Browse products")
#     yield
#     print("logoff")
#     print("Close Browser")

# def test_add_item_to_cart(tc_setup):
#     print("Add item successful")
#
# def test_remove_item_from_cart(tc_setup):
#     print("Remove Item Successful")

#use 'autouse = True' in conftest.py >> then no need to specifically mention the  fixture in methods
def test_add_item_to_cart():
    print("Add item successful")

def test_remove_item_from_cart():
    print("Remove Item Successful")