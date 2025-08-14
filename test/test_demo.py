
import pytest

def test_addition():
    assert 1 + 1 ==2


def test_subtraction():
    assert 5 - 2 ==3
#标签
@pytest.mark.slow
def test_multiplication():
    assert 3*4 ==12
#跳过测试
@pytest.mark.skip(reason="除法尚未实现")
def test_division():
    assert 10 /2 ==5
