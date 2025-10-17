import pytest
from main_3 import solution


params = (
    (1, 8, 15, [-3.0, -5.0]),
    (1, -13, 12, [12.0, 1.0]),
    (-4, 28, -49, 3.5),
    (1, 1, 1, 'корней нет'),
    (2, 0, -18, [3.0, -3.0]),
)

@pytest.mark.parametrize(
    'a, b, c, expected',
    params
)
def test_summarize_params(a, b, c, expected):
    assert solution(a, b, c) == expected

