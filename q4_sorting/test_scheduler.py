import pytest
from Task_Scheduler import main

@pytest.mark.parametrize(
    "fname, expected",
    [
        ("hw_case1.txt", "A B C D E F"),
        ("hw_case2.txt", "A B C D E"),
        ("hw_case3.txt", "B C D A E F"),
        ("hw_case4.txt", "A C B D E F"),
        ("hw_case5.txt", "IMPOSSIBLE"),
    ],
)
def test_hwupdated_cases(fname, expected):
    got = main("inputs/" + fname)
    assert got == expected
