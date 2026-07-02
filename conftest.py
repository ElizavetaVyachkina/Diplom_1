import pytest

from praktikum.burger import Burger

# фикстура создания пустого бургера, для каждого теста
@pytest.fixture
def burger():
    return Burger()