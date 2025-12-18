import pytest

class TestClass:
    @pytest.mark.sanity
    def test_LoginByEmail(self):
        print('Login by email')
        assert True == True

    @pytest.mark.sanity
    def test_LoginByFacebook(self):
        print('Login by facebook')
        assert True == True

    @pytest.mark.sanity
    def test_LoginByTwitter(self):
        print('Login by twitter')
        assert True == True

    @pytest.mark.sanity
    @pytest.mark.regression
    def test_SignUpEmail(self):
        print('Sign up email')
        assert True==True

    @pytest.mark.regression
    def test_SignUpFacebook(self):
        print('Sign up facebook')
        assert True==True

    @pytest.mark.regression
    def test_SignUpTwitter(self):
        print('Sign up twitter')
        assert True==True

# pytest -v -s -m "sanity" C:\Users\freda\Desktop\PythonCourse-master\PythonCourse-master\PyTest\test_Grouping.py
# "sanity and regression"
# "not regression" or "not sanity"