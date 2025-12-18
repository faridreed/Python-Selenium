import pytest

class TestClass:

    @pytest.fixture()   # decorator-will make setup method execute before every test method
    def setup(self):
        print('Launching browser')
        print('Open application')

    def test_login(self, setup):
        print('Login test')

    def test_search(self, setup):
        print('Test search')

    def test_Advancedsearch(self, setup):
        print('Advanced search')