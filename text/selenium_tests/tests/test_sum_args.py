import pytest
from fixtures.fixture1 import func

@pytest.mark.parametrize("numbers, expected",[
    # кейк1: сложение двух простых чисел
    ((2, 5, 5), 12),
    # кейс2: сложение трех и более чисел с разными знаками
    ((-2, 7, 3, -5),3),
    # кейс3 сложение нескольких чисел, включая нули
    ((3, 5, 0, -11, 76, 0),73)
])
def test_sum(func,numbers, expected):
    result = func(*numbers) # *numbers - позволяет раскрыть кортежи
    assert result == expected