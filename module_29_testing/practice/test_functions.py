import math

import pytest 


@pytest.mark.math
def test_nums_square():
    assert 5 * 5 == 25


@pytest.mark.math
def test_nums_division():
    assert 25 / 5 == 5


@pytest.mark.parametrize("degree, result", [(25, 5), (36, 6), (81, 9), (49, 7)])
def test_nums_square_2(degree, result):
    assert math.sqrt(degree) == result

