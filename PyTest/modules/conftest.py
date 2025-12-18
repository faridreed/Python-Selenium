import pytest

@pytest.fixture() # decorator
def setup():
    print('Launching browser')
    yield
    print('\nClosing browser')


