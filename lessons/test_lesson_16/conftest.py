import pytest

@pytest.fixture
def default_list():
    return [1, 2]

@pytest.fixture
def my_list_fixture(default_list):
    print("Создали клиента")
    a = default_list.copy()
    a.append(3)
    yield a
    print("Удаляем нашего клинета после теста")
    default_list.pop(1)
    print(default_list)
