import pytest

class TestClass:
    def test_LoginByEmail(self):
        print('Login by email')
        assert True == True

    def test_LoginByFacebook(self):
        print('Login by facebook')
        assert True == True

    def test_LoginByTwitter(self):
        print('Login by twitter')
        assert True == True

    @pytest.mark.skip
    def test_SignUpEmail(self):
        print('Sign up email')
        assert True==True

    def test_SignUpFacebook(self):
        print('Sign up facebook')
        assert True==True

    def test_SignUpTwitter(self):
        print('Sign up twitter')
        assert True==True