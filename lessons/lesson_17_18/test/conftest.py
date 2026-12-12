import pytest

from lessons.lesson_17_18.api.products_api import ProductsApi
from lessons.lesson_17_18.utils.data_test import data_for_create_product


@pytest.fixture
def products_client():
    return ProductsApi()


@pytest.fixture
def product_id(products_client):
    data = data_for_create_product()
    response = products_client.create_product(*data)
    product_id = response.json()["data"]["id"]
    print(1)
    return product_id


@pytest.fixture
def teardown_product(products_client):
    """Постусловие теста"""
    list_id = []
    print(2)
    yield list_id
    print(6)
    if len(list_id) > 0:
        for i in list_id:
            products_client.delete_product(i)

@pytest.fixture
def setup_teardown_product(product_id, teardown_product):
    print(3)
    yield product_id
    teardown_product.append(product_id)
    print(5)
