import pytest

class TestClass:

    @pytest.fixture()   # decorator-will make setup method execute before/after every test method
    def setup(self):
        print('Open application') # Executes once before every test method
        yield
        print('\nClose application') # Executes once after every test method

    def test_login(self, setup):
        print('Login test')

    def test_search(self, setup):
        print('Test search')

    def test_Advancedsearch(self, setup):
        print('Advanced search')