import pytest
#фикстура метода, позволяющего складывать любое количество чисел
@pytest.fixture
def func():
    def add_numbers(*args):
        return sum(args)
    return add_numbers




