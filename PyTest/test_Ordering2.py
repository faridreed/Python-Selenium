import pytest

class TestClass:
    def test_methodC(self):
        print('This is test method C')

    def test_methodD(self):
        print('This is test method D')

    def test_methodE(self):
        print('This is test method E')

    @pytest.mark.run(order=1)
    def test_methodA(self):
        print('This is test method A')

    @pytest.mark.run(order=2)
    def test_methodB(self):
        print('This is test method B')